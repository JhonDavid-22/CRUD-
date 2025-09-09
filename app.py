from flask import Flask, render_template, request, redirect, url_for
#from flask_sqlalchemy import SQLAlchemy
#from sqlalchemy.orm import Mapped,mapped_column
from flask_migrate import Migrate

from databases import db
from models import Cursos
from forms import CursoForm

app = Flask(__name__)

USER_DB = 'postgres'
USER_PASSWORK = '1234'
SERVER_DB = 'localhost'
NAME_DB = 'demo'
#cadena de coneccion
FULL_URL_DB = f'postgresql://{USER_DB}:{USER_PASSWORK}@{SERVER_DB}/{NAME_DB}'

app.config['SQLALCHEMY_DATABASE_URI'] = FULL_URL_DB

db.init_app(app)

#Migrar el modelo
migrate = Migrate()
migrate.init_app(app, db)

app.config['SECRET_KEY']='llave_secreta'

# #Modelo de datos
# class Cursos(db.Model):
#     id: Mapped[int] = mapped_column(primary_key=True)
#     nombre: Mapped[str] = mapped_column(unique=True)
#     instructor: Mapped[str]
#     topico: Mapped[str]
    
#     def __str__(self):
#         return(
#             f'id:{self.id}, '
#             f'Nombre:{self.nombre}, '
#             f'Instructor:{self.instructor}, '
#             f'Topico:{self.topico}'
#         )
        
@app.route('/')
def inicio():
    cursos = Cursos.query.order_by('id')
    total_cursos = Cursos.query.count()
    return render_template('index.html', total=total_cursos, datos=cursos)

@app.route('/curso/<int:id>')
def ver_curso(id):
    curso = Cursos.query.get(id)
    return render_template('curso.html', dato = curso) 


@app.route('/insertar-curso', methods=['GET', 'POST'])
def insertar_curso():
    curso = Cursos()
    cursoForm = CursoForm(obj=curso)    
    
    if request.method == 'POST':
        if cursoForm.validate_on_submit():
            pass
            cursoForm.populate_obj(curso)
            db.session.add(curso)
            db.session.commit()
            return redirect(url_for('inicio'))  
    return render_template('insertar-curso.html', formulario = cursoForm)


@app.route('/editar-curso/<int:id>', methods=['GET', 'POST'])
def editar_curso(id):
    curso = Cursos.query.get_or_404(id)
    cursoForm = CursoForm(obj=curso)
    if request.method == 'POST':
        if cursoForm.validate_on_submit():
            cursoForm.populate_obj(curso)
            # app.logger.debug(f'Curso a actualizar:{curso}') solo para validar
            db.session.commit()
            return redirect(url_for('inicio'))
    return render_template('editar-curso.html', formulario = cursoForm)

@app.route('/eliminar-curso/<int:id>')
def eliminar_curso(id):
    curso = Cursos.query.get(id)
    db.session.delete(curso)
    db.session.commit()
    return redirect(url_for('inicio'))
        #.venv\Scripts\activate
        