@echo off
REM Crear directorio raíz
mkdir bitacorasPlus
mkdir bitacorasPlus\src

REM Crear subdirectorios
mkdir bitacorasPlus\src\components
mkdir bitacorasPlus\src\pages
mkdir bitacorasPlus\src\forms
mkdir bitacorasPlus\src\services

REM Crear archivos en components
type nul > bitacorasPlus\App.js
type nul > bitacorasPlus\index.js


REM Crear archivos en components
type nul > bitacorasPlus\src\components\Header.js
type nul > bitacorasPlus\src\components\Sidebar.js
type nul > bitacorasPlus\src\components\ProjectCard.js
type nul > bitacorasPlus\src\components\DatTable.js

REM Crear archivos en pages
type nul > bitacorasPlus\src\pages\Dashboard.js
type nul > bitacorasPlus\src\pages\Projects.js
type nul > bitacorasPlus\src\pages\ProjectDetails.js
type nul > bitacorasPlus\src\pages\DailyLogs.js
type nul > bitacorasPlus\src\pages\Issues.js
type nul > bitacorasPlus\src\pages\Inspections.js
type nul > bitacorasPlus\src\pages\Safety.js
type nul > bitacorasPlus\src\pages\Documents.js
type nul > bitacorasPlus\src\pages\TimeTracking.js

REM Crear archivos en el forms
type nul > bitacorasPlus\src\forms\LogForm.js
type nul > bitacorasPlus\src\forms\IssueForm.js
type nul > bitacorasPlus\src\forms\InspectionForm.js
type nul > bitacorasPlus\src\forms\SafetyForm.js
type nul > bitacorasPlus\src\forms\DocumentUpload.js
type nul > bitacorasPlus\src\forms\TimeEntryForm.js

REM Crear archivos en el services
type nul > bitacorasPlus\src\services\api.js

type nul > bitacorasPlus\src\App.js
type nul > bitacorasPlus\src\index.js

echo Estructura bitacorasPlus creada correctamente.
pause

