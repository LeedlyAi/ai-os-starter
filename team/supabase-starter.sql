-- Team source of truth: starter tables. Run once in the Supabase SQL editor.
-- Status words match the Notion Tasks database so an agent bus (Chapter 2) can reuse them.

create table if not exists public.agents (
  id          text primary key,             -- e.g. 'content-writer'
  job         text not null,                -- one line: what it does
  human_owner text not null,                -- the person accountable for it
  may_touch   text[] not null default '{}', -- systems it may read or write
  active      boolean not null default true,
  created_at  timestamptz not null default now()
);

create table if not exists public.run_log (
  id          bigint generated always as identity primary key,
  agent_id    text references public.agents(id),
  human_owner text not null,
  goal        text not null,
  status      text not null default 'running'
              check (status in ('queued','running','done','blocked')),
  result      text,
  started_at  timestamptz not null default now(),
  finished_at timestamptz
);

-- Your first data table: replace with whatever you keep in a spreadsheet today.
create table if not exists public.contacts (
  id         bigint generated always as identity primary key,
  name       text not null,
  company    text,
  email      text,
  source     text,
  owner      text,                            -- person or agent
  created_at timestamptz not null default now()
);

-- Lock everything down. Grant access with policies once you know who needs what.
alter table public.agents   enable row level security;
alter table public.run_log  enable row level security;
alter table public.contacts enable row level security;
