.bail on

begin;

create temp table new_input (
  uid integer primary key,
  lemmas text not null,
  pos not null
);

.mode tabs
.import 'input.tsv' new_input --skip 1

--select *
--  from new_input a join input b using (gid)
--  where a.lemmas != b.lemmas or a.gid != b.gid;

insert into input (uid, lemmas, pos)
select * from new_input
  where uid not in (select uid from input);

commit;
