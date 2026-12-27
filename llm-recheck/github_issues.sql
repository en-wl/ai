begin;
.bail on
.mode tabs
drop table if exists github_issues;
create table github_issues (
  uid integer not null,
  size integer,
  issue_num integer,
  section text
);
.import 'github_issues.tsv' github_issues --skip 1

commit;
