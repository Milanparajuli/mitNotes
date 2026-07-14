@echo off
cd /d "D:\MIT\first semester\Exam note\MIT_Study_Notes"
echo Building course pages...
node build-website.js
echo Copying dashboard...
copy website\index.html website\index_course.html
copy index.html website\index.html
echo Done! Dashboard preserved.
