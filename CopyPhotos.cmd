@echo off
chcp 65001 >nul
setlocal
set "src=E:\3 курс\web 6\photo"
set "dest=%~dp0app\static\app\content"
if not exist "%src%\photo1.jpg" goto missing
if not exist "%src%\photo2.jpg" goto missing
copy /Y "%src%\photo1.jpg" "%dest%\photo1.jpg" >nul || goto fail
copy /Y "%src%\photo2.jpg" "%dest%\photo2.jpg" >nul || goto fail
echo Обе фотографии скопированы в проект. Обновите страницу в браузере с помощью Ctrl+F5.
pause
exit /b 0
:missing
echo Проверьте, что в папке "%src%" есть photo1.jpg и photo2.jpg.
pause
exit /b 1
:fail
echo Ошибка копирования. Проверьте доступ к папке проекта.
pause
exit /b 1
