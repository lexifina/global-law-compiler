import re,json,hashlib
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
terms='''ordenanza ordenanzas ordenamiento municipal municipales municipalidad municipio municipios intendente intendencia concejales deliberante departamento ejecutivo ejecución cumplimiento aplicación promulgación publicación sanción resolución resoluciones disposición disposiciones autorización autorizado autorizar autorízase aprobación apruébase derógase comuníquese publíquese archívese reglamentación reglamentario reglamento artículo artículos inciso incisos capítulo constitución constitucional jurisdicción jurisdiccional autoridad autoridades competente competentes competencia competencias procedimiento procedimientos expediente expedientes administrativo administrativa administrativos administrativas administración notificación notificaciones ministerio secretaría subsecretaría dirección director directora general provincia provincial provinciales nacional nacionales gobierno legislatura legislación normativa servicios servicio público pública públicos públicas obras construcción mantenimiento transporte tránsito tránsito circulación establecimiento establecimientos funcionamiento condiciones requisitos derechos obligaciones responsabilidad seguridad educación asistencia desarrollo planificación protección correspondiente correspondientes cualquier cualquiera presente presentes siguientes siguiente precedente establecido establecida establecidos establecidas establece disposiciones deberá deberán conformidad cumplimiento solicitud información documentación intervención organización actividades actividad instrumento personal término necesario necesaria necesarios necesarias ejecución designación modificación modificaciones facultades atribuciones infracciones prohibición tratamiento comisión espacio espacios concejo presupuesto'''.split()
terms=sorted(set(terms)-{'presupuesto'})
fix={}
for w in terms:
 if len(w)<8:continue
 for j in range(1,len(w)-2):
  z=w[:j]+w[j:j+2][::-1]+w[j+2:]
  if z not in terms and z!=w:fix[z]=w
def matches(t,l):
 if l!='es':return []
 return [(m.start(),m.end(),len(m[0])+100*int(bool(re.search(r'\b'+fix[m[0].lower()]+r'\b',t.lower())))) for m in re.finditer(r'\b\w+\b',t) if m[0].lower() in fix]
