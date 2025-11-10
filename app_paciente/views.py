from django.shortcuts import render, redirect, get_object_or_404
from .models import Paciente, Terapeuta

# Página de inicio
def inicio_live_side(request):
    return render(request, 'inicio.html')

# Agregar paciente
def agregar_paciente(request):
    if request.method == 'POST':
        Paciente.objects.create(
            nom_pac=request.POST.get('nom_pac'),
            ape_pac=request.POST.get('ape_pac'),
            edad_pac=request.POST.get('edad_pac'),
            genero_pac=request.POST.get('genero_pac'),
            tel_pac=request.POST.get('tel_pac'),
            correo_pac=request.POST.get('correo_pac'),
            direccion_pac=request.POST.get('direccion_pac')
        )
        return redirect('ver_pacientes')
    return render(request, 'pacientes/agregar_paciente.html')

# Ver pacientes
def ver_pacientes(request):
    pacientes = Paciente.objects.all()
    return render(request, 'pacientes/ver_pacientes.html', {'pacientes': pacientes})

# Actualizar paciente (mostrar formulario)
def actualizar_paciente(request, id):
    paciente = get_object_or_404(Paciente, pk=id)
    return render(request, 'pacientes/actualizar_paciente.html', {'paciente': paciente})

# Realizar actualización
def realizar_actualizacion_paciente(request, id):
    paciente = get_object_or_404(Paciente, pk=id)
    if request.method == 'POST':
        paciente.nom_pac = request.POST.get('nom_pac')
        paciente.ape_pac = request.POST.get('ape_pac')
        paciente.edad_pac = request.POST.get('edad_pac')
        paciente.genero_pac = request.POST.get('genero_pac')
        paciente.tel_pac = request.POST.get('tel_pac')
        paciente.correo_pac = request.POST.get('correo_pac')
        paciente.direccion_pac = request.POST.get('direccion_pac')
        paciente.save()
        return redirect('ver_pacientes')
    return redirect('ver_pacientes')

# Borrar paciente
def borrar_paciente(request, id):
    paciente = get_object_or_404(Paciente, pk=id)
    if request.method == 'POST':
        paciente.delete()
        return redirect('ver_pacientes')
    return render(request, 'pacientes/borrar_paciente.html', {'paciente': paciente})

# Crear terapeuta
def agregar_terapeuta(request):
    if request.method == 'POST':
        nom = request.POST['nom_tep']
        ape = request.POST['ape_tep']
        esp = request.POST['especialidad_tep']
        tel = request.POST['tel_tep']
        correo = request.POST['correo_tep']
        hor = request.POST['horario_tep']
        exp = request.POST['experiencia_tep']
        Terapeuta.objects.create(
            nom_tep=nom, ape_tep=ape, especialidad_tep=esp,
            tel_tep=tel, correo_tep=correo, horario_tep=hor, experiencia_tep=exp
        )
        return redirect('ver_terapeuta')
    return render(request, 'terapeuta/agregar_terapeuta.html')


# Ver terapeutas
def ver_terapeuta(request):
    terapeutas = Terapeuta.objects.all()
    return render(request, 'terapeuta/ver_terapeuta.html', {'terapeutas': terapeutas})


# Formulario para actualizar terapeuta
def actualizar_terapeuta(request, id):
    terapeuta = get_object_or_404(Terapeuta, id=id)
    return render(request, 'terapeuta/actualizar_terapeuta.html', {'terapeuta': terapeuta})


# Guardar actualización
def realizar_actualizacion_terapeuta(request, id):
    terapeuta = get_object_or_404(Terapeuta, id=id)
    if request.method == 'POST':
        terapeuta.nom_tep = request.POST['nom_tep']
        terapeuta.ape_tep = request.POST['ape_tep']
        terapeuta.especialidad_tep = request.POST['especialidad_tep']
        terapeuta.tel_tep = request.POST['tel_tep']
        terapeuta.correo_tep = request.POST['correo_tep']
        terapeuta.horario_tep = request.POST['horario_tep']
        terapeuta.experiencia_tep = request.POST['experiencia_tep']
        terapeuta.save()
        return redirect('ver_terapeuta')


# Borrar terapeuta
def borrar_terapeuta(request, id):
    terapeuta = get_object_or_404(Terapeuta, id=id)
    if request.method == 'POST':
        terapeuta.delete()
        return redirect('ver_terapeuta')
    return render(request, 'terapeuta/borrar_terapeuta.html', {'terapeuta': terapeuta})
