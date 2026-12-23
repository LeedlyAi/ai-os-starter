-- Agent bus: starter tables. Run once in the Supabase SQL editor, after supabase-starter.sql.
-- Guide: https://leedly.com/how-to-ai/agent-bus/
--
-- One table of jobs. Agents claim a job, do it, and mark it done or blocked.
-- Anything that reaches the outside world waits for a person's approval.
-- Put people on the roster (public.agents) too, so an agent can hand a question to a person.

create extension if not exists pgcrypto;

-- 1. The job queue ---------------------------------------------------------
create table if not exists public.agent_tasks (
  id              uuid primary key default gen_random_uuid(),
  created_at      timestamptz not null default now(),
  created_by      text not null,                              -- roster id of whoever queued it
  assigned_agent  text not null references public.agents(id),
  title           text not null,                              -- one line, starts with a verb
  job_type        text not null default 'general',
  input           jsonb not null default '{}',
  status          text not null default 'queued'
                  check (status in ('queued','running','needs_approval','done','blocked')),
  external_effect text not null default 'none'
                  check (external_effect in ('none','send','publish','spend','enroll','launch','live_change')),
  approved_by     text,                                       -- a person's name, never an agent
  next_agent      text references public.agents(id),          -- who gets the output next
  claimed_at      timestamptz,
  completed_at    timestamptz,
  output          jsonb,
  error           text
);
create index if not exists agent_tasks_queue on public.agent_tasks (assigned_agent, status);

-- 2. The bulletin: short signed notes agents leave for the team ------------
create table if not exists public.agent_bulletin (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  author     text not null,                                   -- roster id
  task_id    uuid references public.agent_tasks(id) on delete set null,
  body       text not null,                                   -- 1 to 3 sentences
  link       text                                             -- where the result is
);

-- 3. Shared lessons: corrections every agent reads before a job ------------
create table if not exists public.agent_lessons (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  lesson     text not null,                                   -- the rule, one sentence
  reason     text,                                            -- the person's own words
  given_by   text not null,
  skill      text,                                            -- null = every skill
  client     text,                                            -- null = every client
  active     boolean not null default true
);

-- 4. Rule: nothing reaches the outside world without a person's yes ---------
create or replace function public.agent_tasks_gate() returns trigger
language plpgsql as $$
begin
  if new.external_effect <> 'none' then
    if new.approved_by is null and new.status in ('queued','running') then
      new.status := 'needs_approval';
    elsif new.approved_by is not null and new.status = 'needs_approval' then
      new.status := 'queued';
    end if;
  end if;
  if new.status in ('done','blocked') and new.completed_at is null then
    new.completed_at := now();
  end if;
  return new;
end $$;

drop trigger if exists agent_tasks_gate on public.agent_tasks;
create trigger agent_tasks_gate before insert or update on public.agent_tasks
  for each row execute function public.agent_tasks_gate();

-- 5. Handoff and bulletin when a job finishes -------------------------------
create or replace function public.agent_tasks_finish() returns trigger
language plpgsql as $$
begin
  if new.status in ('done','blocked') and old.status is distinct from new.status then
    insert into public.agent_bulletin (author, task_id, body)
    values (new.assigned_agent, new.id,
            case when new.status = 'done' then 'Done: ' || new.title
                 else 'Blocked: ' || new.title || coalesce(' (' || new.error || ')', '') end);
    if new.status = 'done' and new.next_agent is not null then
      insert into public.agent_tasks (created_by, assigned_agent, title, job_type, input)
      values (new.assigned_agent, new.next_agent, 'Follow up: ' || new.title, new.job_type,
              coalesce(new.output, '{}'::jsonb) || jsonb_build_object('from_task', new.id));
    end if;
  end if;
  return new;
end $$;

drop trigger if exists agent_tasks_finish on public.agent_tasks;
create trigger agent_tasks_finish after update on public.agent_tasks
  for each row execute function public.agent_tasks_finish();

-- 6. Claim: only takes a job that is still queued, so two agents never do the same one
create or replace function public.claim_task(p_task uuid, p_agent text)
returns setof public.agent_tasks
language sql as $$
  update public.agent_tasks
     set status = 'running', claimed_at = now()
   where id = p_task and assigned_agent = p_agent and status = 'queued'
  returning *;
$$;

-- 7. Morning view: what needs a person today --------------------------------
create or replace view public.agent_brief with (security_invoker = true) as
  select 'needs approval' as reason, id, assigned_agent, title, created_at
    from public.agent_tasks where status = 'needs_approval'
  union all
  select 'blocked in the last 24 hours', id, assigned_agent, title, completed_at
    from public.agent_tasks where status = 'blocked' and completed_at > now() - interval '24 hours'
  union all
  select 'queued over 24 hours, nobody claimed it', id, assigned_agent, title, created_at
    from public.agent_tasks where status = 'queued' and created_at < now() - interval '24 hours';

-- Lock everything down. Give each agent its own key and a policy for its own rows.
-- Only people should be able to set approved_by.
alter table public.agent_tasks    enable row level security;
alter table public.agent_bulletin enable row level security;
alter table public.agent_lessons  enable row level security;
