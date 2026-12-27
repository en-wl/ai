#!/bin/sh

set -e
set -x

cp -a github-issues/input.tsv github-issues/github_issues.tsv .
sqlite3 data.db < merge.sql
sqlite3 data.db < github_issues.sql
cp -a input.tsv github-issues/input-orig.tsv

