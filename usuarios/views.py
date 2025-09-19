from django.contrib import messages
from django.http import JsonResponse
<<<<<<< HEAD
from .models import Aplicacion, Evento, Usuario, Vacante
=======
import requests
from .models import Aplicacion, Comentario, Evento, Experiencia, Galeria, Usuario, Vacante
>>>>>>> ec3b0b2 (Propuesta de pagina)
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
import json
from django.contrib.auth import get_user_model
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import datetime, timedelta
from django.template.loader import render_to_string
from django.core.paginator import Paginator
<<<<<<< HEAD
from django.db.models import Q
=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
import re
from django.utils.dateparse import parse_datetime
from django.utils.crypto import get_random_string
from django.core.mail import EmailMultiAlternatives
from django.db.models import Q
from django.conf import settings
<<<<<<< HEAD

def welcome(request):
    return render(request, 'welcome.html')

def registro(request):
    return render(request, 'login.html')

def vista_usuario(request):
    return render(request, 'usuarios/dashU.html')

=======
def welcome(request):
    return render(request, 'welcome.html')
def registro(request):
    return render(request, 'login.html')
def vista_usuario(request):
    return render(request, 'usuarios/dashU.html')
>>>>>>> ec3b0b2 (Propuesta de pagina)
def login_view(request):
    if request.method == 'POST':
        correo = request.POST.get('correo')
        contrasena = request.POST.get('password')
        try:
            user_obj = Usuario.objects.get(email=correo)
            user = authenticate(request, username=user_obj.username, password=contrasena)
        except Usuario.DoesNotExist:
            print("Usuario NO encontrado con ese correo")
            user = None
        if user is not None:
            if user.is_active:
                login(request, user)
                if user.rol == 'admin':
                    return redirect('dashboard')
                else:
                    return redirect('vista_usuario')
            else:
                messages.error(request, 'Tu cuenta está inactiva.')
        else:
            messages.error(request, 'Correo o contraseña incorrectos.')
<<<<<<< HEAD

    return render(request, 'usuarios/login.html')

=======
    return render(request, 'usuarios/login.html')
>>>>>>> ec3b0b2 (Propuesta de pagina)
def registrarse(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')             
        apellidos = request.POST.get('apellidos')        
        username = request.POST.get('username')
        correo = request.POST.get('email')
        contrasena1 = request.POST.get('password1')
        contrasena2 = request.POST.get('password2')
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        if contrasena1 != contrasena2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return redirect('login')

        if Usuario.objects.filter(username=username).exists():
            messages.error(request, 'Este nombre de usuario ya está en uso.')
            return redirect('login')

        if Usuario.objects.filter(email=correo).exists():
            messages.error(request, 'Ya existe un usuario con este correo.')
            return redirect('login')
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        nuevo_usuario = Usuario.objects.create_user(
            username=username,
            first_name=nombre,
            last_name=apellidos,
            email=correo,
            password=contrasena1,
            rol='user'
        )
<<<<<<< HEAD

        messages.success(request, 'Registro exitoso. Ya puedes iniciar sesión.')
        return redirect('login')

    return redirect('login')

@login_required
def bienvenida(request):
    return render(request, 'usuarios/bienvenida.html')

def cerrar_sesion(request):
    logout(request)
    return redirect('login')
@login_required
def vista_admin(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario') 
    return render(request, 'admin/d_admin.html')
def vista_admin(request):
    administradores = Usuario.objects.filter(rol='admin')
    return render(request, 'admin/d_admin.html', {'administradores': administradores})

=======
        messages.success(request, 'Registro exitoso. Ya puedes iniciar sesión.')
        return redirect('login')
    return redirect('login')
@login_required
def bienvenida(request):
    return render(request, 'usuarios/bienvenida.html')
def cerrar_sesion(request):
    logout(request)
    return redirect('login')
def vista_admin(request):
    administradores = Usuario.objects.filter(rol='admin')
    return render(request, 'admin/d_admin.html', {'administradores': administradores})
>>>>>>> ec3b0b2 (Propuesta de pagina)
@login_required
def vista_admin(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
<<<<<<< HEAD
    
    limite = timezone.now() - timedelta(hours=48)
    Evento.objects.filter(fin__lt=limite).delete()

=======
    limite = timezone.now() - timedelta(hours=48)
    Evento.objects.filter(fin__lt=limite).delete()
>>>>>>> ec3b0b2 (Propuesta de pagina)
    total_usuarios = Usuario.objects.filter(rol='user').count()
    total_admins = Usuario.objects.filter(rol='admin').count()
    vacantes_activas = Vacante.objects.filter(activa=True).count()
    vacantes_no_activas = Vacante.objects.filter(activa=False).count()
    solicitudes_vistas = Aplicacion.objects.filter(vista=True).count()
    solicitudes_no_vistas = Aplicacion.objects.filter(vista=False).count()
<<<<<<< HEAD

    ahora = timezone.localtime()
    hoy = ahora.date()
    manana = hoy + timedelta(days=1)

    inicio_dia = timezone.make_aware(datetime.combine(hoy, datetime.min.time()))
    fin_dia = timezone.make_aware(datetime.combine(hoy, datetime.max.time()))

=======
    ahora = timezone.localtime()
    hoy = ahora.date()
    manana = hoy + timedelta(days=1)
    inicio_dia = timezone.make_aware(datetime.combine(hoy, datetime.min.time()))
    fin_dia = timezone.make_aware(datetime.combine(hoy, datetime.max.time()))
>>>>>>> ec3b0b2 (Propuesta de pagina)
    citas_hoy = Evento.objects.filter(
        usuario=request.user, 
        inicio__range=(ahora, fin_dia)
    ).order_by('inicio')
<<<<<<< HEAD

    inicio_manana = timezone.make_aware(datetime.combine(manana, datetime.min.time()))
    fin_manana = timezone.make_aware(datetime.combine(manana, datetime.max.time()))

=======
    inicio_manana = timezone.make_aware(datetime.combine(manana, datetime.min.time()))
    fin_manana = timezone.make_aware(datetime.combine(manana, datetime.max.time()))
>>>>>>> ec3b0b2 (Propuesta de pagina)
    cita_proxima_manana = Evento.objects.filter(
        usuario=request.user, 
        inicio__range=(inicio_manana, fin_manana)
    ).order_by('inicio').first()
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
    contexto = {
        'opcion_activa': 'dashboard',
        'total_usuarios': total_usuarios,
        'total_admins': total_admins,
        'vacantes_activas': vacantes_activas,
        'vacantes_no_activas': vacantes_no_activas,
        'solicitudes_vistas': solicitudes_vistas,
        'solicitudes_no_vistas': solicitudes_no_vistas,
        'citas_hoy': citas_hoy,
        'cita_proxima_manana': cita_proxima_manana,
    }
<<<<<<< HEAD

    return render(request, 'admin/d_admin.html', contexto)

def administradores(request):
    return render(request, 'admin/administradores.html')

def usuarios(request):
    return render(request, 'admin/usuarios.html')

def perfil(request):
    return render(request, 'admin/perfil.html')

def perfilU(request):
    return render(request, 'usuarios/perfil.html')

def convocatoria(request):
    vacantes = Vacante.objects.all()

=======
    return render(request, 'admin/d_admin.html', contexto)
def administradores(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
    return render(request, 'admin/administradores.html')
def usuarios(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
    return render(request, 'admin/usuarios.html')
def perfil(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
    return render(request, 'admin/perfil.html')
def perfilU(request):
    return render(request, 'usuarios/perfil.html')
def convocatoria(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
    vacantes = Vacante.objects.all()
>>>>>>> ec3b0b2 (Propuesta de pagina)
    return render(request, 'admin/convocatoria.html', {
        'vacante': vacantes,
        'modelo': Vacante, 
    })
<<<<<<< HEAD

def solicitud(request):
    return render(request, 'admin/solicitudes.html')

def listar_solicitudes(request):
=======
def solicitud(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
    return render(request, 'admin/solicitudes.html')
def listar_solicitudes(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
>>>>>>> ec3b0b2 (Propuesta de pagina)
    vista = request.GET.get('vista', '')
    nombre = request.GET.get('nombre', '')
    vacante = request.GET.get('vacante', '')
    correo = request.GET.get('correo', '')
<<<<<<< HEAD

    aplicaciones = Aplicacion.objects.all()

=======
    aplicaciones = Aplicacion.objects.all()
>>>>>>> ec3b0b2 (Propuesta de pagina)
    if vista == 'true':
        aplicaciones = aplicaciones.filter(vista=True)
    elif vista == 'false':
        aplicaciones = aplicaciones.filter(vista=False)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
    if nombre:
        aplicaciones = aplicaciones.filter(nombre__icontains=nombre)
    if vacante:
        aplicaciones = aplicaciones.filter(vacante__titulo__icontains=vacante)
    if correo:
        aplicaciones = aplicaciones.filter(correo__icontains=correo)
<<<<<<< HEAD

    aplicaciones = aplicaciones.order_by('vista', 'id')

    return render(request, 'admin/parcial_solicitudes.html', {'aplicaciones': aplicaciones})

=======
    aplicaciones = aplicaciones.order_by('vista', 'id')
    return render(request, 'admin/parcial_solicitudes.html', {'aplicaciones': aplicaciones})
>>>>>>> ec3b0b2 (Propuesta de pagina)
def marcar_solicitud(request, pk):
    if request.method == 'POST':
        app = get_object_or_404(Aplicacion, pk=pk)
        app.vista = not app.vista
        app.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
def eliminar_solicitud(request, pk):
    if request.method == 'POST':
        app = get_object_or_404(Aplicacion, pk=pk)
        app.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})
<<<<<<< HEAD

def calendario(request):
    return render(request, 'admin/calendario.html')

def calendarioU(request):
    return render(request, 'usuarios/calendario.html')

def vacantesU(request):
    vacantes = Vacante.objects.filter(activa=True).order_by('-destacada', '-fecha_creacion')

=======
def calendario(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
    return render(request, 'admin/calendario.html')
def calendarioU(request):
    return render(request, 'usuarios/calendario.html')
def vacantesU(request):
    vacantes = Vacante.objects.filter(activa=True).order_by('-destacada', '-fecha_creacion')
>>>>>>> ec3b0b2 (Propuesta de pagina)
    for vacante in vacantes:
        vacante.ya_aplico = False
        if request.user.is_authenticated:
            vacante.ya_aplico = Aplicacion.objects.filter(
                usuario=request.user, vacante=vacante
            ).exists()

    return render(request, "usuarios/vacantes.html", {"vacantes": vacantes})
<<<<<<< HEAD


=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
def agregar_administrador(request):
    if request.method == 'POST':
        try:
            Usuario.objects.create(
                username=request.POST['username'],
                password=make_password(request.POST['password']), 
                first_name=request.POST['first_name'],
                last_name=request.POST['last_name'],
                email=request.POST['email'],
                is_superuser=request.POST.get('is_superuser') == 'on',
                is_staff=request.POST.get('is_staff') == 'on',
                is_active=True,
                rol='admin'
            )
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
<<<<<<< HEAD

User = get_user_model()

@login_required
def cargar_administradores(request):
=======
User = get_user_model()
@login_required
def cargar_administradores(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
>>>>>>> ec3b0b2 (Propuesta de pagina)
    administradores = User.objects.filter(is_staff=True).exclude(id=request.user.id)
    return render(request, 'admin/administradores.html', {
        'administradores': administradores
    })
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@login_required
@csrf_exempt
def agregar_administrador(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        try:
            is_superuser = data.get('is_superuser', False)

            if is_superuser and not request.user.is_superuser:
                return JsonResponse({'success': False, 'message': 'No tienes permisos para asignar superusuario'}, status=403)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
            user = Usuario.objects.create_user(
                username=data['email'],
                email=data['email'],
                first_name=data['nombre'],
                last_name=data['apellido'],
                password=data['password'],
                is_staff=True, 
                is_superuser=is_superuser,
                rol='admin',
                is_active=True
            )
            user.save()
            return JsonResponse({'success': True})
<<<<<<< HEAD

        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)

=======
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)})
    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)
>>>>>>> ec3b0b2 (Propuesta de pagina)
def obtener_admin(request, id):
    admin = User.objects.get(id=id)
    return JsonResponse({
        'first_name': admin.first_name,
        'last_name': admin.last_name,
        'email': admin.email,
        'is_staff': admin.is_staff,
        'is_superuser': admin.is_superuser,
        'rol': admin.rol
    })
<<<<<<< HEAD
User = get_user_model()
=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@login_required
def actualizar_admin(request, id):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            admin = Usuario.objects.get(id=id)
<<<<<<< HEAD

            admin.first_name = data.get('nombre', admin.first_name)
            admin.last_name = data.get('apellido', admin.last_name)
            admin.email = data.get('correo', admin.email)

            nuevo_rol = data.get('rol', admin.rol)
            admin.rol = nuevo_rol

            admin.is_staff = True if nuevo_rol == 'admin' else False

=======
            admin.first_name = data.get('nombre', admin.first_name)
            admin.last_name = data.get('apellido', admin.last_name)
            admin.email = data.get('correo', admin.email)
            nuevo_rol = data.get('rol', admin.rol)
            admin.rol = nuevo_rol
            admin.is_staff = True if nuevo_rol == 'admin' else False
>>>>>>> ec3b0b2 (Propuesta de pagina)
            if request.user.is_superuser:
                admin.is_superuser = data.get('is_superuser', admin.is_superuser)
            elif data.get('is_superuser', admin.is_superuser) != admin.is_superuser:
                return JsonResponse({'success': False, 'message': 'No tienes permisos para asignar superusuario'}, status=403)
<<<<<<< HEAD

            nueva_contraseña = data.get('password', '').strip()
            if nueva_contraseña:
                admin.set_password(nueva_contraseña)

            admin.save()
            return JsonResponse({'success': True})

=======
            nueva_contraseña = data.get('password', '').strip()
            if nueva_contraseña:
                admin.set_password(nueva_contraseña)
            admin.save()
            return JsonResponse({'success': True})
>>>>>>> ec3b0b2 (Propuesta de pagina)
        except Usuario.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Administrador no encontrado'}, status=404)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
<<<<<<< HEAD

    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)

User = get_user_model()
=======
    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@login_required
def eliminar_admin(request, id):
    if request.method == 'POST':
        if not request.user.is_superuser:
            return JsonResponse({'success': False, 'message': 'No tienes permisos para eliminar administradores.'}, status=403)
        try:
            admin = User.objects.get(id=id)
            admin.delete()
            return JsonResponse({'success': True})
        except User.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Administrador no encontrado'}, status=404)
    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)
<<<<<<< HEAD

User = get_user_model()
=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@login_required
def listar_administradores_ajax(request):
    nombre = request.GET.get('nombre', '').strip()
    email = request.GET.get('email', '').strip()
    pagina = int(request.GET.get('pagina', 1))
    per_page = 10
<<<<<<< HEAD

    qs = User.objects.filter(is_staff=True, rol='admin').exclude(id=request.user.id)

=======
    qs = User.objects.filter(is_staff=True, rol='admin').exclude(id=request.user.id)
>>>>>>> ec3b0b2 (Propuesta de pagina)
    if nombre:
        qs = qs.filter(Q(first_name__icontains=nombre) | Q(last_name__icontains=nombre))
    if email:
        qs = qs.filter(email__icontains=email)
<<<<<<< HEAD

    paginator = Paginator(qs.order_by('first_name', 'last_name'), per_page)
    page_obj = paginator.get_page(pagina)

=======
    paginator = Paginator(qs.order_by('first_name', 'last_name'), per_page)
    page_obj = paginator.get_page(pagina)
>>>>>>> ec3b0b2 (Propuesta de pagina)
    admins_list = []
    for admin in page_obj.object_list:
        admins_list.append({
            'id': admin.id,
            'first_name': admin.first_name,
            'last_name': admin.last_name,
            'email': admin.email,
            'is_staff': admin.is_staff,
            'is_superuser': admin.is_superuser,
            'rol': admin.rol,
        })
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
    return JsonResponse({
        'administradores': admins_list,
        'pagina_actual': page_obj.number,
        'total_paginas': paginator.num_pages,
        'total_items': paginator.count,
    })
<<<<<<< HEAD

@login_required
def cargar_usuarios(request):
=======
@login_required
def cargar_usuarios(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
>>>>>>> ec3b0b2 (Propuesta de pagina)
    usuarios = User.objects.filter(is_staff=False).exclude(id=request.user.id)
    return render(request, 'admin/usuarios.html', {
        'usuarios': usuarios
    })
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@login_required
@csrf_exempt
def agregar_usuario(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
            user = Usuario.objects.create_user(
                username=data['email'],
                email=data['email'],
                first_name=data['nombre'],
                last_name=data['apellido'],
                password=data['password'],
                is_staff=False,
                is_superuser=False,
                is_active=True,
                rol='user'
            )
            user.save()
            return JsonResponse({'success': True})
<<<<<<< HEAD

        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)

    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)

=======
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=500)
    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@login_required
def eliminar_usuario(request, id):
    if request.method == 'POST':
        try:
            usuario = User.objects.get(id=id)
            usuario.delete()
            return JsonResponse({'success': True})
        except User.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Usuario no encontrado'}, status=404)
    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt 
@login_required
def obtener_usuario(request, id):
    try:
        usuario = Usuario.objects.get(id=id)
        return JsonResponse({
            'first_name': usuario.first_name,
            'last_name': usuario.last_name,
            'email': usuario.email,
            'username': usuario.username,
            'is_staff': usuario.is_staff,
            'is_superuser': usuario.is_superuser,
            'rol': usuario.rol
        })
    except Usuario.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Usuario no encontrado'}, status=404)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@login_required
def actualizar_usuario(request, id):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            usuario = Usuario.objects.get(id=id)
<<<<<<< HEAD

            usuario.first_name = data.get('nombre', usuario.first_name)
            usuario.last_name = data.get('apellido', usuario.last_name)
            usuario.email = data.get('correo', usuario.email)

            nuevo_rol = data.get('rol', usuario.rol)
            usuario.rol = nuevo_rol

=======
            usuario.first_name = data.get('nombre', usuario.first_name)
            usuario.last_name = data.get('apellido', usuario.last_name)
            usuario.email = data.get('correo', usuario.email)
            nuevo_rol = data.get('rol', usuario.rol)
            usuario.rol = nuevo_rol
>>>>>>> ec3b0b2 (Propuesta de pagina)
            if nuevo_rol == 'admin':
                usuario.is_staff = True
            else:
                usuario.is_staff = False
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
            if request.user.is_superuser:
                usuario.is_superuser = data.get('is_superuser', usuario.is_superuser)
            elif data.get('is_superuser', usuario.is_superuser) != usuario.is_superuser:
                return JsonResponse({'success': False, 'message': 'No tienes permisos para asignar superusuario'}, status=403)

            nueva_contraseña = data.get('password', '').strip()
            if nueva_contraseña:
                usuario.set_password(nueva_contraseña)
<<<<<<< HEAD

            usuario.save()

=======
            usuario.save()
>>>>>>> ec3b0b2 (Propuesta de pagina)
            return JsonResponse({
                'success': True,
                'first_name': usuario.first_name,
                'last_name': usuario.last_name,
                'email': usuario.email,
                'username': usuario.username,
                'is_staff': usuario.is_staff,
                'is_superuser': usuario.is_superuser,
                'rol': usuario.rol,
            })
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        except Usuario.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Usuario no encontrado'}, status=404)
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)

    return JsonResponse({'success': False, 'message': 'Método no permitido'}, status=405)
<<<<<<< HEAD

@login_required
def editar_perfil(request):
    user = request.user

    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        errores = []

=======
@login_required
def editar_perfil(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
    user = request.user
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        errores = []
>>>>>>> ec3b0b2 (Propuesta de pagina)
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        imagen = request.FILES.get('imagen')
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        if not first_name:
            errores.append("El nombre es obligatorio.")
        if not last_name:
            errores.append("El apellido es obligatorio.")
        if not email:
            errores.append("El correo electrónico es obligatorio.")
        elif not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
            errores.append("El correo electrónico no es válido.")
        if imagen and not imagen.content_type.startswith('image/'):
            errores.append("El archivo debe ser una imagen.")
<<<<<<< HEAD

        if errores:
            return JsonResponse({'success': False, 'errors': errores})

=======
        if errores:
            return JsonResponse({'success': False, 'errors': errores})
>>>>>>> ec3b0b2 (Propuesta de pagina)
        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        if imagen:
            user.imagen = imagen
        if password:
            user.set_password(password)
        user.save()
<<<<<<< HEAD

        return JsonResponse({'success': True, 'message': 'Perfil actualizado correctamente.'})

    return render(request, 'admin/perfil.html', {'user': user})

def editar_perfilU(request):
    user = request.user

    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        errores = []

=======
        return JsonResponse({'success': True, 'message': 'Perfil actualizado correctamente.'})
    return render(request, 'admin/perfil.html', {'user': user})
def editar_perfilU(request):
    user = request.user
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        errores = []
>>>>>>> ec3b0b2 (Propuesta de pagina)
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        imagen = request.FILES.get('imagen')
        curriculum = request.FILES.get('curriculum')
        if not first_name:
            errores.append("El nombre es obligatorio.")
        if not last_name:
            errores.append("El apellido es obligatorio.")
        if not email:
            errores.append("El correo electrónico es obligatorio.")
        elif not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
            errores.append("El correo electrónico no es válido.")
        if imagen and not imagen.content_type.startswith('image/'):
            errores.append("El archivo de imagen no es válido.")
        if curriculum and curriculum.content_type != 'application/pdf':
            errores.append("El currículum debe estar en formato PDF.")
<<<<<<< HEAD

        if errores:
            return JsonResponse({'success': False, 'errors': errores})

=======
        if errores:
            return JsonResponse({'success': False, 'errors': errores})
>>>>>>> ec3b0b2 (Propuesta de pagina)
        user.first_name = first_name
        user.last_name = last_name
        user.email = email
        if imagen:
            user.imagen = imagen
        if curriculum:
            user.curriculum = curriculum
        if password:
            user.set_password(password)
        user.save()
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        return JsonResponse({
            'success': True,
            'message': 'Perfil actualizado correctamente.',
            'imagen_url': user.imagen.url if user.imagen else None,
            'curriculum_url': user.curriculum.url if user.curriculum else None
        })
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
    return render(request, 'usuarios/perfil.html', {
        'user': user,
        'opcion_activa': 'perfil'
    })
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
def guardar_evento(request):
    if request.method == 'POST' and request.user.is_authenticated:
        try:
            data = json.loads(request.body)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
            nuevo_evento = Evento.objects.create(
                usuario=request.user,
                titulo=f"Cita con {data['persona']}",
                inicio=parse_datetime(data['inicio']),
                fin=parse_datetime(data['fin']),
                telefono=data['telefono'],
                enlace=data['enlace'],
                persona=data['persona'],
<<<<<<< HEAD
                email=data.get('email', '')  # Aquí agregamos el email
            )

            return JsonResponse({'status': 'ok', 'id': nuevo_evento.id})

        except Exception as e:
            print("❌ ERROR al guardar cita:", e)
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'No autorizado'}, status=403)

def vista_calendario(request):
    eventos = Evento.objects.filter(usuario=request.user)  
    lista_eventos = []

=======
                email=data.get('email', '') 
            )
            return JsonResponse({'status': 'ok', 'id': nuevo_evento.id})
        except Exception as e:
            print("❌ ERROR al guardar cita:", e)
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'No autorizado'}, status=403)
def vista_calendario(request):
    eventos = Evento.objects.filter(usuario=request.user)  
    lista_eventos = []
>>>>>>> ec3b0b2 (Propuesta de pagina)
    for evento in eventos:
        lista_eventos.append({
            'title': evento.titulo,
            'start': evento.fecha_inicio.isoformat(),
            'end': evento.fecha_fin.isoformat() if evento.fecha_fin else None,
            'url': evento.url if evento.url else '',
        })
<<<<<<< HEAD

    return render(request, 'calendario.html', {
        'eventos_json': json.dumps(lista_eventos)
    })

def vista_calendarioU(request):
    eventos = Evento.objects.filter(usuario=request.user) 
    lista_eventos = []

=======
    return render(request, 'calendario.html', {
        'eventos_json': json.dumps(lista_eventos)
    })
def vista_calendarioU(request):
    eventos = Evento.objects.filter(usuario=request.user) 
    lista_eventos = []
>>>>>>> ec3b0b2 (Propuesta de pagina)
    for evento in eventos:
        lista_eventos.append({
            'title': evento.titulo,
            'start': evento.fecha_inicio.isoformat(),
            'end': evento.fecha_fin.isoformat() if evento.fecha_fin else None,
            'url': evento.url if evento.url else '',
        })

    return render(request, 'usuarios/calendario.html', {
        'eventos_json': json.dumps(lista_eventos)
    })
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
def cargar_eventos(request):
    eventos = Evento.objects.filter(usuario=request.user)
    eventos_list = []
    for e in eventos:
        eventos_list.append({
            "id": str(e.id),
            "title": e.titulo,
            "start": e.inicio.isoformat(),
            "end": e.fin.isoformat(),
            "extendedProps": {
                "telefono": e.telefono,
                "email": e.email or "",
                "enlace": e.enlace,
                "persona": e.persona,
            }
        })
    return JsonResponse(eventos_list, safe=False)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
def cargar_eventosU(request):
    eventos = Evento.objects.filter(usuario=request.user) 
    eventos_list = []
    for e in eventos:
        eventos_list.append({
            "id": str(e.id),
            "title": e.titulo,
            "start": e.inicio.isoformat(),
            "end": e.fin.isoformat(),
            "extendedProps": {
                "telefono": e.telefono,
                "email": e.email or "",
                "enlace": e.enlace,
                "persona": e.persona,
            }
        })
    return JsonResponse(eventos_list, safe=False)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@require_http_methods(["PUT"])
def actualizar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
<<<<<<< HEAD
    
=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'status': 'error', 'message': 'JSON inválido'}, status=400)
<<<<<<< HEAD
    
=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
    persona = data.get('persona')
    email = data.get('email')
    telefono = data.get('telefono')
    enlace = data.get('enlace')
    titulo = data.get('titulo')
    inicio_str = data.get('inicio')
    fin_str = data.get('fin')
<<<<<<< HEAD

    if not all([titulo, persona, telefono, inicio_str, fin_str]):
        return JsonResponse({'status': 'error', 'message': 'Faltan campos obligatorios'}, status=400)
    
    telefono = re.sub(r'[^0-9]', '', telefono)
    
=======
    if not all([titulo, persona, telefono, inicio_str, fin_str]):
        return JsonResponse({'status': 'error', 'message': 'Faltan campos obligatorios'}, status=400)
    telefono = re.sub(r'[^0-9]', '', telefono)
>>>>>>> ec3b0b2 (Propuesta de pagina)
    inicio = parse_datetime(inicio_str)
    fin = parse_datetime(fin_str)
    if not inicio or not fin:
        return JsonResponse({'status': 'error', 'message': 'Formato de fecha inválido'}, status=400)
<<<<<<< HEAD
    
    if fin <= inicio:
        return JsonResponse({'status': 'error', 'message': 'La fecha/hora de fin debe ser posterior al inicio'}, status=400)

=======
    if fin <= inicio:
        return JsonResponse({'status': 'error', 'message': 'La fecha/hora de fin debe ser posterior al inicio'}, status=400)
>>>>>>> ec3b0b2 (Propuesta de pagina)
    evento.titulo = titulo
    evento.persona = persona
    evento.telefono = telefono
    evento.email = email
    evento.enlace = enlace
    evento.inicio = inicio
    evento.fin = fin
    evento.save()
<<<<<<< HEAD
    
    return JsonResponse({'status': 'ok', 'message': 'Evento actualizado correctamente'})

=======
    return JsonResponse({'status': 'ok', 'message': 'Evento actualizado correctamente'})
>>>>>>> ec3b0b2 (Propuesta de pagina)
@require_http_methods(["DELETE"])
def eliminar_evento(request, evento_id):
    evento = get_object_or_404(Evento, id=evento_id)
    evento.delete()
    return JsonResponse({'status': 'ok', 'message': 'Evento eliminado'})
<<<<<<< HEAD

def filtrar_convocatorias_ajax(request):
=======
def filtrar_convocatorias_ajax(request):
    if request.user.rol != 'admin':
        return redirect('vista_usuario')
>>>>>>> ec3b0b2 (Propuesta de pagina)
    vacantes = Vacante.objects.all()
    busqueda = request.GET.get('busqueda', '')
    estado = request.GET.get('estado_mexico', '')
    nivel = request.GET.get('nivel', '')
    destacada = request.GET.get('destacada', '')
    activa = request.GET.get('activa', '')
<<<<<<< HEAD

    if busqueda:
        vacantes = vacantes.filter(Q(titulo__icontains=busqueda) | Q(descripcion_corta__icontains=busqueda))

    if estado:
        vacantes = vacantes.filter(estado_mexico=estado)

    if nivel:
        vacantes = vacantes.filter(nivel=nivel)

=======
    if busqueda:
        vacantes = vacantes.filter(Q(titulo__icontains=busqueda) | Q(descripcion_corta__icontains=busqueda))
    if estado:
        vacantes = vacantes.filter(estado_mexico=estado)
    if nivel:
        vacantes = vacantes.filter(nivel=nivel)
>>>>>>> ec3b0b2 (Propuesta de pagina)
    if destacada == 'true':
        vacantes = vacantes.filter(destacada=True)
    elif destacada == 'false':
        vacantes = vacantes.filter(destacada=False)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
    if activa == 'true':
        vacantes = vacantes.filter(activa=True)
    elif activa == 'false':
        vacantes = vacantes.filter(activa=False)
<<<<<<< HEAD

    html = render_to_string('admin/parcial_vacantes.html', {'vacante': vacantes})
    return JsonResponse({'html': html})

=======
    html = render_to_string('admin/parcial_vacantes.html', {'vacante': vacantes})
    return JsonResponse({'html': html})
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@require_http_methods(["POST"])
def vacante_agregar(request):
    try:
        data = json.loads(request.body)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        vacante = Vacante.objects.create(
            titulo=data.get('titulo', ''),
            descripcion_corta=data.get('descripcion_corta', ''),
            descripcion=data.get('descripcion', ''),
            estado_mexico=data.get('estado_mexico', ''),
            nivel=data.get('nivel', 'FT'),
            destacada=data.get('destacada', False),
            activa=data.get('activa', True)
        )
        return JsonResponse({'success': True, 'id': vacante.id})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@require_http_methods(["GET"])
def vacante_detalle(request, id):
    vacante = get_object_or_404(Vacante, id=id)
    data = {
        'id': vacante.id,
        'titulo': vacante.titulo,
        'descripcion_corta': vacante.descripcion_corta,
        'descripcion': vacante.descripcion,
        'estado_mexico': vacante.estado_mexico,
        'nivel': vacante.nivel,
        'destacada': vacante.destacada,
        'activa': vacante.activa
    }
    return JsonResponse(data)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@require_http_methods(["PUT"])
def vacante_editar(request, id):
    vacante = get_object_or_404(Vacante, id=id)
    try:
        data = json.loads(request.body)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        vacante.titulo = data.get('titulo', vacante.titulo)
        vacante.descripcion_corta = data.get('descripcion_corta', vacante.descripcion_corta)
        vacante.descripcion = data.get('descripcion', vacante.descripcion)
        vacante.estado_mexico = data.get('estado_mexico', vacante.estado_mexico)
        vacante.nivel = data.get('nivel', vacante.nivel)
        vacante.destacada = data.get('destacada', vacante.destacada)
        vacante.activa = data.get('activa', vacante.activa)
        vacante.save()

        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
@require_http_methods(["DELETE"])
def vacante_eliminar(request, id):
    vacante = get_object_or_404(Vacante, id=id)
    try:
        vacante.delete()
        return JsonResponse({'success': True})
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
@login_required
def vista_usuario(request):
    solicitudes_vistas = Aplicacion.objects.filter(usuario=request.user, vista=True).count()
    solicitudes_no_vistas = Aplicacion.objects.filter(usuario=request.user, vista=False).count()
<<<<<<< HEAD

    ahora = timezone.localtime()
    hoy = ahora.date()
    manana = hoy + timedelta(days=1)

    inicio_dia = timezone.make_aware(datetime.combine(hoy, datetime.min.time()))
    fin_dia = timezone.make_aware(datetime.combine(hoy, datetime.max.time()))

=======
    ahora = timezone.localtime()
    hoy = ahora.date()
    manana = hoy + timedelta(days=1)
    inicio_dia = timezone.make_aware(datetime.combine(hoy, datetime.min.time()))
    fin_dia = timezone.make_aware(datetime.combine(hoy, datetime.max.time()))
>>>>>>> ec3b0b2 (Propuesta de pagina)
    citas_hoy = Evento.objects.filter(
        usuario=request.user, 
        inicio__range=(ahora, fin_dia)
    ).order_by('inicio')
<<<<<<< HEAD

    inicio_manana = timezone.make_aware(datetime.combine(manana, datetime.min.time()))
    fin_manana = timezone.make_aware(datetime.combine(manana, datetime.max.time()))

=======
    inicio_manana = timezone.make_aware(datetime.combine(manana, datetime.min.time()))
    fin_manana = timezone.make_aware(datetime.combine(manana, datetime.max.time()))
>>>>>>> ec3b0b2 (Propuesta de pagina)
    cita_proxima_manana = Evento.objects.filter(
        usuario=request.user, 
        inicio__range=(inicio_manana, fin_manana)
    ).order_by('inicio').first()
<<<<<<< HEAD

    aplicaciones_no_vistas = Aplicacion.objects.filter(usuario=request.user, vista=False).order_by('-id')

=======
    aplicaciones_no_vistas = Aplicacion.objects.filter(usuario=request.user, vista=False).order_by('-id')
>>>>>>> ec3b0b2 (Propuesta de pagina)
    contexto = {
        'opcion_activa': 'vista_usuario',
        'solicitudes_vistas': solicitudes_vistas,
        'solicitudes_no_vistas': solicitudes_no_vistas,
        'citas_hoy': citas_hoy,
        'cita_proxima_manana': cita_proxima_manana,
        'aplicaciones_no_vistas': aplicaciones_no_vistas,
    }
<<<<<<< HEAD

    return render(request, 'usuarios/dashU.html', contexto)

def obtener_datos_usuario(request, vacante_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "No autenticado"}, status=401)

    usuario = request.user
    aplicacion = Aplicacion.objects.filter(usuario=usuario, vacante_id=vacante_id).first()

=======
    return render(request, 'usuarios/dashU.html', contexto)
def obtener_datos_usuario(request, vacante_id):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "No autenticado"}, status=401)
    usuario = request.user
    aplicacion = Aplicacion.objects.filter(usuario=usuario, vacante_id=vacante_id).first()
>>>>>>> ec3b0b2 (Propuesta de pagina)
    data = {
        "nombre": f"{usuario.first_name} {usuario.last_name}".strip() or (aplicacion.nombre if aplicacion else ""),
        "correo": usuario.email or (aplicacion.correo if aplicacion else ""),
        "direccion": aplicacion.direccion if aplicacion else "",
        "telefono": aplicacion.telefono if aplicacion else "",
        "imagen": usuario.imagen.url if usuario.imagen else (aplicacion.imagen.url if aplicacion and aplicacion.imagen else ""),
        "curriculum": usuario.curriculum.url if usuario.curriculum else (aplicacion.curriculum.url if aplicacion and aplicacion.curriculum else "")
    }
    return JsonResponse(data)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@csrf_exempt
def aplicar_vacante(request, vacante_id):
    if request.method == "POST":
        try:
            vacante = Vacante.objects.get(id=vacante_id)
        except Vacante.DoesNotExist:
            return JsonResponse({"error": "Vacante no encontrada"}, status=404)
<<<<<<< HEAD

        usuario = request.user
        if Aplicacion.objects.filter(usuario=usuario, vacante=vacante).exists():
            return JsonResponse({"error": "Ya aplicaste a esta vacante"}, status=400)

=======
        usuario = request.user
        if Aplicacion.objects.filter(usuario=usuario, vacante=vacante).exists():
            return JsonResponse({"error": "Ya aplicaste a esta vacante"}, status=400)
>>>>>>> ec3b0b2 (Propuesta de pagina)
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        direccion = request.POST.get('direccion', '')
        telefono = request.POST.get('telefono')
        imagen = request.FILES.get('imagen')
        curriculum = request.FILES.get('curriculum') 
<<<<<<< HEAD

        if not nombre or not correo or not telefono or not (curriculum or usuario.curriculum):
            return JsonResponse({"error": "Faltan campos obligatorios"}, status=400)

        if not imagen and usuario.imagen:
            imagen = usuario.imagen

        if not curriculum and usuario.curriculum:
            curriculum = usuario.curriculum

=======
        if not nombre or not correo or not telefono or not (curriculum or usuario.curriculum):
            return JsonResponse({"error": "Faltan campos obligatorios"}, status=400)
        if not imagen and usuario.imagen:
            imagen = usuario.imagen
        if not curriculum and usuario.curriculum:
            curriculum = usuario.curriculum
>>>>>>> ec3b0b2 (Propuesta de pagina)
        aplicacion = Aplicacion.objects.create(
            usuario=usuario,
            vacante=vacante,
            nombre=nombre,
            correo=correo,
            direccion=direccion,
            telefono=telefono,
            imagen=imagen,
            curriculum=curriculum
        )
<<<<<<< HEAD

        return JsonResponse({"success": "Aplicación enviada correctamente"})
    else:
        return JsonResponse({"error": "Método no permitido"}, status=405)
    
=======
        return JsonResponse({"success": "Aplicación enviada correctamente"})
    else:
        return JsonResponse({"error": "Método no permitido"}, status=405)
>>>>>>> ec3b0b2 (Propuesta de pagina)
@login_required
def obtener_aplicacion(request, id):
    try:
        app = get_object_or_404(Aplicacion, id=id, usuario=request.user)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        data = {
            "id": app.id,
            "nombre": app.nombre or "",
            "correo": app.correo or "",
            "telefono": app.telefono or "",
            "direccion": app.direccion or "",
            "imagen": app.imagen.url if app.imagen else "",
            "curriculum": app.curriculum.url if app.curriculum else "",
        }
<<<<<<< HEAD

        return JsonResponse(data)
    
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)

=======
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
>>>>>>> ec3b0b2 (Propuesta de pagina)
@login_required
def editar_aplicacion(request, pk):
    if request.method == "POST":
        app = Aplicacion.objects.get(pk=pk, usuario=request.user)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
        app.nombre = request.POST.get("nombre", app.nombre)
        app.correo = request.POST.get("correo", app.correo)
        app.telefono = request.POST.get("telefono", app.telefono)
        app.direccion = request.POST.get("direccion", app.direccion)
<<<<<<< HEAD

        if "imagen" in request.FILES:
            app.imagen = request.FILES["imagen"]

        if "curriculum" in request.FILES:
            app.curriculum = request.FILES["curriculum"]

        app.save()

=======
        if "imagen" in request.FILES:
            app.imagen = request.FILES["imagen"]
        if "curriculum" in request.FILES:
            app.curriculum = request.FILES["curriculum"]
        app.save()
>>>>>>> ec3b0b2 (Propuesta de pagina)
        return JsonResponse({
            "id": app.id,
            "nombre": app.nombre,
            "correo": app.correo,
            "telefono": app.telefono,
            "direccion": app.direccion,
            "imagen_url": app.imagen.url if app.imagen else None,
            "curriculum_url": app.curriculum.url if app.curriculum else None,
        })
    return JsonResponse({"error": "Método no permitido"}, status=405)
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
@login_required
def eliminar_aplicacion(request, pk):
    if request.method == "POST":
        app = Aplicacion.objects.get(pk=pk, usuario=request.user)
        app.delete()
        return JsonResponse({"success": True})
    return JsonResponse({"error": "Método no permitido"}, status=405)
<<<<<<< HEAD

def filtrar_vacantes_ajax(request):
    vacantes = Vacante.objects.filter(activa=True)

=======
def filtrar_vacantes_ajax(request):
    vacantes = Vacante.objects.filter(activa=True)
>>>>>>> ec3b0b2 (Propuesta de pagina)
    busqueda = request.GET.get('busqueda', '').strip()
    estado = request.GET.get('estado_mexico', '')
    nivel = request.GET.get('nivel', '')
    destacada = request.GET.get('destacada', '')

    if busqueda:
        vacantes = vacantes.filter(
            Q(titulo__icontains=busqueda) |
            Q(descripcion__icontains=busqueda) |
            Q(descripcion_corta__icontains=busqueda)
        )
    if estado:
        vacantes = vacantes.filter(estado_mexico=estado)
    if nivel:
        vacantes = vacantes.filter(nivel=nivel)
    if destacada == 'true':
        vacantes = vacantes.filter(destacada=True)
    elif destacada == 'false':
        vacantes = vacantes.filter(destacada=False)
        
    vacantes = vacantes.order_by('-destacada', '-fecha_creacion')

    if request.user.is_authenticated:
        aplicadas = set(
            Aplicacion.objects.filter(usuario=request.user)
            .values_list('vacante_id', flat=True)
        )
        for v in vacantes:
            v.ya_aplico = v.id in aplicadas
    else:
        for v in vacantes:
            v.ya_aplico = False

    html = render_to_string('usuarios/parcial_vacantes.html', {
        'vacantes': vacantes,
        'user': request.user
    })
    return JsonResponse({'html': html})
<<<<<<< HEAD

User = get_user_model()

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
def _plantilla_email_html(nombre, nueva_contrasena, soporte_email=None):
    soporte = soporte_email or getattr(settings, "DEFAULT_FROM_EMAIL", "soporte@tuapp.com")
    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <head>
      <meta charset="UTF-8" />
      <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
      <style>
        body {{
          margin:0; padding:0; background:#f5f7fb; font-family: Arial, Helvetica, sans-serif;
        }}
        .container {{
          max-width: 600px; margin: 30px auto; background: #ffffff; border-radius: 14px;
          box-shadow: 0 6px 20px rgba(0,0,0,0.08); overflow: hidden;
        }}
        .header {{
          background: linear-gradient(135deg,#6a11cb 0%, #2575fc 100%);
          color: #fff; padding: 24px 28px;
        }}
        .header h1 {{
          margin: 0; font-size: 22px; letter-spacing: .3px;
        }}
        .content {{ padding: 26px 28px; color:#333; }}
        .saludo {{ font-size: 16px; margin-bottom: 10px; }}
        .texto {{ font-size: 14px; line-height: 1.6; color:#555; }}
        .pass-box {{
          display:inline-block; background:#eef5ff; border:1px dashed #2575fc; border-radius: 10px;
          padding: 14px 18px; margin: 18px 0; font-size: 18px; letter-spacing: 1.4px; color:#1b5fd4;
          font-weight: bold;
        }}
        .btn {{
          display:inline-block; text-decoration:none; background:#2575fc; color:#fff; padding:12px 18px;
          border-radius:10px; margin-top:8px; font-weight:600;
        }}
        .footer {{
          border-top:1px solid #eee; padding:16px 28px; font-size:12px; color:#999; text-align:center;
        }}
      </style>
    </head>
    <body>
      <div class="container">
        <div class="header">
          <h1>Recuperación de contraseña</h1>
        </div>
        <div class="content">
          <p class="saludo">Hola{f" {nombre}" if nombre else ""} 👋,</p>
          <p class="texto">
            Hemos generado una nueva contraseña para tu cuenta. Puedes usarla para iniciar sesión
            y te recomendamos cambiarla desde tu perfil por una que recuerdes.
          </p>

          <div class="pass-box">{nueva_contrasena}</div>

          <p class="texto">
            Si no solicitaste este cambio, por favor responde a este correo o escríbenos a <b>{soporte}</b>.
          </p>
        </div>
        <div class="footer">
          © {settings.SITE_NAME if hasattr(settings, "SITE_NAME") else "Tu Aplicación"} — Equipo de soporte
        </div>
      </div>
    </body>
    </html>
    """
def recuperar_contrasena(request):
    ctx = {}
    if request.method == "POST":
        correo = (request.POST.get("correo") or "").strip()
<<<<<<< HEAD

        user = User.objects.filter(Q(email__iexact=correo)).first()

=======
        user = User.objects.filter(Q(email__iexact=correo)).first()
>>>>>>> ec3b0b2 (Propuesta de pagina)
        nueva_pass = get_random_string(
            length=10,
            allowed_chars='ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789@#$_'
        )
<<<<<<< HEAD

        if user:
            user.set_password(nueva_pass)
            user.save()

=======
        if user:
            user.set_password(nueva_pass)
            user.save()
>>>>>>> ec3b0b2 (Propuesta de pagina)
            asunto = "Tu nueva contraseña"
            html = _plantilla_email_html(
                nombre=(getattr(user, "first_name", "") or getattr(user, "nombre", "")),
                nueva_contrasena=nueva_pass,
                soporte_email=getattr(settings, "DEFAULT_FROM_EMAIL", None)
            )
<<<<<<< HEAD

=======
>>>>>>> ec3b0b2 (Propuesta de pagina)
            email = EmailMultiAlternatives(
                subject=asunto,
                body=f"Hola, tu nueva contraseña es: {nueva_pass}",
                from_email=getattr(settings, "DEFAULT_FROM_EMAIL", "no-reply@tuapp.com"),
                to=[correo],
            )
            email.attach_alternative(html, "text/html")
            email.send()
<<<<<<< HEAD

        ctx["success"] = True

=======
        ctx["success"] = True
>>>>>>> ec3b0b2 (Propuesta de pagina)
        if not user:
             ctx["error"] = "El correo no está registrado."
        else:
             ctx["success"] = True
<<<<<<< HEAD

    return render(request, "auth/recuperar_contrasena.html", ctx)
=======
    return render(request, "auth/recuperar_contrasena.html", ctx)

def inicioPrincipal(request):
    # Galería (slider de imágenes)
    imagenes = Galeria.objects.all().order_by('-fecha')

    # Videos (testimonios)
    videos = Experiencia.objects.all().order_by('-fecha')

    # Comentarios aprobados de la BD
    comentarios = Comentario.objects.filter(aprobado=True).order_by('-fecha')[:10]

    # Renderizar la plantilla
    return render(request, "usuarios/inicioP.html", {
        "imagenes": imagenes,
        "videos": videos,
        "comentarios": comentarios
    })

@login_required
def mis_comentarios(request):
    """Renderiza la tabla de comentarios del usuario logueado"""
    comentarios = Comentario.objects.filter(usuario=request.user).order_by('-fecha')
    return render(request, "usuarios/mis_comentarios.html", {
        "comentarios": comentarios
    })

@login_required
@csrf_exempt
def agregar_comentario(request):
    if request.method == "POST":
        texto = request.POST.get("comentario", "").strip()
        rating = int(request.POST.get("rating", 5))

        if not texto:
            return JsonResponse({"ok": False, "msg": "El comentario no puede estar vacío."})

        Comentario.objects.create(
            usuario=request.user,
            comentario=texto,
            rating=rating,
            aprobado=False
        )
        return JsonResponse({"ok": True, "msg": "Comentario enviado y pendiente de aprobación."})

    return JsonResponse({"ok": False, "msg": "Método no permitido."})

@login_required
@csrf_exempt
def eliminar_comentario(request, comentario_id):
    if request.method == "POST":
        comentario = get_object_or_404(Comentario, id=comentario_id, usuario=request.user)
        comentario.delete()
        return JsonResponse({"ok": True, "msg": "Comentario eliminado correctamente."})
    return JsonResponse({"ok": False, "msg": "Método no permitido."})

@login_required
@csrf_exempt
def editar_comentario(request, comentario_id):
    if request.method == "POST":
        comentario = get_object_or_404(Comentario, id=comentario_id, usuario=request.user)
        nuevo_texto = request.POST.get("comentario", "").strip()
        nuevo_rating = int(request.POST.get("rating", comentario.rating))

        if not nuevo_texto:
            return JsonResponse({"ok": False, "msg": "El comentario no puede estar vacío."})

        comentario.comentario = nuevo_texto
        comentario.rating = nuevo_rating
        comentario.save()
        return JsonResponse({"ok": True, "msg": "Comentario actualizado correctamente."})

    return JsonResponse({"ok": False, "msg": "Método no permitido."})


@login_required
def gestionar_comentarios(request):
    if request.user.rol != "admin":
        return redirect("vista_usuario")

    comentarios = Comentario.objects.select_related("usuario").order_by("-fecha")
    return render(request, "admin/comentarios.html", {"comentarios": comentarios})


@login_required
@csrf_exempt
def toggle_aprobacion_comentario(request, comentario_id):
    if request.user.rol != "admin":
        return JsonResponse({"ok": False, "msg": "No autorizado."}, status=403)

    if request.method == "POST":
        comentario = get_object_or_404(Comentario, id=comentario_id)
        comentario.aprobado = not comentario.aprobado
        comentario.save()
        estado = "Aprobado" if comentario.aprobado else "Pendiente"
        return JsonResponse({"ok": True, "msg": f"Comentario marcado como {estado}.", "aprobado": comentario.aprobado})

    return JsonResponse({"ok": False, "msg": "Método no permitido."}, status=405)


@login_required
@csrf_exempt
def eliminar_comentario_admin(request, comentario_id):
    if request.user.rol != "admin":
        return JsonResponse({"ok": False, "msg": "No autorizado."}, status=403)

    if request.method == "POST":
        comentario = get_object_or_404(Comentario, id=comentario_id)
        comentario.delete()
        return JsonResponse({"ok": True, "msg": "Comentario eliminado correctamente."})

    return JsonResponse({"ok": False, "msg": "Método no permitido."}, status=405)

def cargar_galeria(request):
    imagenes = Galeria.objects.all().order_by('-fecha')
    experiencias = Experiencia.objects.all().order_by('-fecha')
    return render(request, "admin/galeria.html", {
        "imagenes": imagenes,
        "experiencias": experiencias
    })


def agregar_imagen(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        imagen = request.FILES.get("imagen")

        if titulo and imagen:
            img = Galeria.objects.create(titulo=titulo, imagen=imagen)
            return JsonResponse({
                "success": True,
                "id": img.id,
                "titulo": img.titulo,
                "imagen": img.imagen.url,
                "fecha": img.fecha.strftime("%d/%m/%Y %H:%M")
            })
        return JsonResponse({"success": False, "msg": "Faltan datos"})

def editar_imagen(request, id):
    imagen = get_object_or_404(Galeria, id=id)
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        archivo = request.FILES.get("imagen")

        if titulo:
            imagen.titulo = titulo
        if archivo:
            imagen.imagen = archivo
        imagen.save()

        return JsonResponse({
            "success": True,
            "id": imagen.id,
            "titulo": imagen.titulo,
            "imagen": imagen.imagen.url,
            "fecha": imagen.fecha.strftime("%d/%m/%Y %H:%M")
        })
    return JsonResponse({"success": False, "msg": "Método inválido"})

def eliminar_imagen(request, id):
    imagen = get_object_or_404(Galeria, id=id)
    imagen.delete()
    return JsonResponse({"success": True, "id": id})

def agregar_experiencia(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        video = request.FILES.get("video")

        if titulo and video:
            exp = Experiencia.objects.create(titulo=titulo, video=video)
            return JsonResponse({
                "success": True,
                "id": exp.id,
                "titulo": exp.titulo,
                "video": exp.video.url,
                "fecha": exp.fecha.strftime("%d/%m/%Y %H:%M")
            })
    return JsonResponse({"success": False})


def editar_experiencia(request, id):
    if request.method == "POST":
        try:
            exp = Experiencia.objects.get(id=id)
            exp.titulo = request.POST.get("titulo", exp.titulo)
            if "video" in request.FILES:
                exp.video = request.FILES["video"]
            exp.save()
            return JsonResponse({
                "success": True,
                "id": exp.id,
                "titulo": exp.titulo,
                "video": exp.video.url,
                "fecha": exp.fecha.strftime("%d/%m/%Y %H:%M")
            })
        except Experiencia.DoesNotExist:
            return JsonResponse({"success": False, "error": "No existe"})
    return JsonResponse({"success": False})


def eliminar_experiencia(request, id):
    if request.method == "POST":
        try:
            exp = Experiencia.objects.get(id=id)
            exp.delete()
            return JsonResponse({"success": True})
        except Experiencia.DoesNotExist:
            return JsonResponse({"success": False})
    return JsonResponse({"success": False})


@csrf_exempt
def proxy_chatbot(request):
    if request.method == "POST":
        data = json.loads(request.body)

        r = requests.post(
            "https://leo1una.app.n8n.cloud/webhook/f406671e-c954-4691-b39a-66c90aa2f103/chat",
            json=data
        )

        try:
            return JsonResponse(r.json(), safe=False)
        except Exception:
            return JsonResponse({"error": "Respuesta inválida de n8n", "text": r.text}, status=500)

    return JsonResponse({"error": "Método no permitido"}, status=405)
>>>>>>> ec3b0b2 (Propuesta de pagina)
