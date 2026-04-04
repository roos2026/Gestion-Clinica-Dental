import React, { useState } from 'react';

const treatments = [
  { name: 'Limpieza Dental', description: 'Profilaxis completa y eliminación de sarro', price: 2500, icon: '✦' },
  { name: 'Blanqueamiento', description: 'Blanqueamiento profesional con luz LED', price: 8500, icon: '◈' },
  { name: 'Ortodoncia', description: 'Brackets metálicos o estéticos', price: 35000, icon: '⊞' },
  { name: 'Implante Dental', description: 'Implante de titanio con corona incluida', price: 45000, icon: '◉' },
  { name: 'Extracción', description: 'Extracción simple o quirúrgica', price: 3000, icon: '✧' },
  { name: 'Resina / Empaste', description: 'Restauración estética del color del diente', price: 4000, icon: '◇' },
  { name: 'Endodoncia', description: 'Tratamiento de conducto radicular', price: 12000, icon: '⊕' },
  { name: 'Carillas Dentales', description: 'Carillas de porcelana de alta estética', price: 18000, icon: '◆' },
];

const team = [
  { name: 'Dra. Ana Méndez', role: 'Directora Clínica · Odontología General', initials: 'AM' },
  { name: 'Dr. Carlos Ruiz', role: 'Especialista en Ortodoncia', initials: 'CR' },
  { name: 'Dra. Sofía Peña', role: 'Implantología y Cirugía Oral', initials: 'SP' },
];

const gallery = [
  { label: 'Blanqueamiento', before: '#c8b89a', after: '#f5f0e8' },
  { label: 'Ortodoncia', before: '#b8a898', after: '#f0ece4' },
  { label: 'Carillas', before: '#c2aa8f', after: '#faf7f2' },
];

export default function PublicPage() {
  const [activeSection, setActiveSection] = useState('');
  const [formData, setFormData] = useState({ name: '', phone: '', date: '', treatment: '' });
  const [submitted, setSubmitted] = useState(false);

  const scrollTo = (id: string) => {
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });
    setActiveSection(id);
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setSubmitted(true);
  };

  const whatsapp = '18091234567';
  const whatsappUrl = `https://wa.me/${whatsapp}?text=Hola,%20me%20interesa%20agendar%20una%20cita%20en%20Coolchandeds`;

  return (
    <div style={{ fontFamily: "'Georgia', serif", background: '#faf9f7', color: '#1a1a1a', margin: 0, padding: 0 }}>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;600&family=DM+Sans:wght@300;400;500&display=swap');
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { overflow-x: hidden; }
        .nav-link { cursor: pointer; font-family: 'DM Sans', sans-serif; font-size: 13px; font-weight: 400; color: #faf9f7; letter-spacing: 1.5px; text-transform: uppercase; padding: 6px 0; border-bottom: 1px solid transparent; transition: border-color 0.2s; }
        .nav-link:hover { border-bottom-color: #c9a96e; }
        .treat-card { background: white; border: 0.5px solid #e8e4dc; border-radius: 4px; padding: 1.75rem; transition: transform 0.2s, box-shadow 0.2s; cursor: default; }
        .treat-card:hover { transform: translateY(-4px); box-shadow: 0 12px 40px rgba(0,0,0,0.07); }
        .btn-gold { background: #c9a96e; color: white; border: none; border-radius: 3px; padding: 14px 32px; font-family: 'DM Sans', sans-serif; font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; cursor: pointer; transition: background 0.2s; }
        .btn-gold:hover { background: #b8955c; }
        .btn-outline { background: transparent; color: #c9a96e; border: 1px solid #c9a96e; border-radius: 3px; padding: 13px 32px; font-family: 'DM Sans', sans-serif; font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; cursor: pointer; transition: all 0.2s; }
        .btn-outline:hover { background: #c9a96e; color: white; }
        .form-input { width: 100%; padding: 12px 14px; border: 0.5px solid #d8d4cc; border-radius: 3px; font-family: 'DM Sans', sans-serif; font-size: 14px; background: white; color: #1a1a1a; outline: none; transition: border-color 0.2s; }
        .form-input:focus { border-color: #c9a96e; }
        .section-tag { font-family: 'DM Sans', sans-serif; font-size: 11px; letter-spacing: 3px; text-transform: uppercase; color: #c9a96e; margin-bottom: 1rem; display: block; }
        .display-font { font-family: 'Cormorant Garamond', serif; }
        .body-font { font-family: 'DM Sans', sans-serif; }
      `}</style>

      {/* NAV */}
      <nav style={{ position: 'fixed', top: 0, left: 0, right: 0, zIndex: 100, background: '#1a2744', padding: '0 2rem', height: '64px', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
        <span className="display-font" style={{ fontSize: '22px', fontWeight: 600, color: '#faf9f7', letterSpacing: '1px' }}>
          Coolchandeds
        </span>
        <div style={{ display: 'flex', gap: '2rem' }}>
          {[['tratamientos', 'Tratamientos'], ['nosotros', 'Nosotros'], ['galeria', 'Galería'], ['cita', 'Cita'], ['contacto', 'Contacto']].map(([id, label]) => (
            <span key={id} className="nav-link" onClick={() => scrollTo(id)}>{label}</span>
          ))}
        </div>
      </nav>

      {/* HERO */}
      <section style={{ minHeight: '100vh', background: 'linear-gradient(160deg, #1a2744 60%, #2d4070 100%)', display: 'flex', alignItems: 'center', paddingTop: '64px' }}>
        <div style={{ maxWidth: '1100px', margin: '0 auto', padding: '4rem 2rem', display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '4rem', alignItems: 'center' }}>
          <div>
            <span className="section-tag">Clínica Dental · Santo Domingo</span>
            <h1 className="display-font" style={{ fontSize: '62px', fontWeight: 300, color: '#faf9f7', lineHeight: 1.1, marginBottom: '1.5rem' }}>
              Tu sonrisa,<br /><em style={{ color: '#c9a96e' }}>nuestra pasión</em>
            </h1>
            <p className="body-font" style={{ fontSize: '16px', color: '#a8b4cc', lineHeight: 1.8, marginBottom: '2.5rem', maxWidth: '420px' }}>
              Atención dental de alta calidad con tecnología moderna y un equipo especializado comprometido con tu salud bucal.
            </p>
            <div style={{ display: 'flex', gap: '1rem' }}>
              <button className="btn-gold" onClick={() => scrollTo('cita')}>Agendar cita</button>
              <button className="btn-outline" onClick={() => scrollTo('tratamientos')}>Ver tratamientos</button>
            </div>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
            {[['15+', 'Años de experiencia'], ['8,000+', 'Pacientes atendidos'], ['12', 'Especialidades'], ['98%', 'Satisfacción']].map(([num, label]) => (
              <div key={label} style={{ background: 'rgba(255,255,255,0.05)', border: '0.5px solid rgba(201,169,110,0.3)', borderRadius: '4px', padding: '1.5rem', textAlign: 'center' }}>
                <p className="display-font" style={{ fontSize: '36px', fontWeight: 600, color: '#c9a96e', marginBottom: '4px' }}>{num}</p>
                <p className="body-font" style={{ fontSize: '12px', color: '#a8b4cc', letterSpacing: '0.5px' }}>{label}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* TRATAMIENTOS */}
      <section id="tratamientos" style={{ padding: '6rem 2rem', background: '#faf9f7' }}>
        <div style={{ maxWidth: '1100px', margin: '0 auto' }}>
          <div style={{ textAlign: 'center', marginBottom: '4rem' }}>
            <span className="section-tag">Lo que ofrecemos</span>
            <h2 className="display-font" style={{ fontSize: '44px', fontWeight: 300, color: '#1a2744' }}>Nuestros tratamientos</h2>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', gap: '1.25rem' }}>
            {treatments.map(t => (
              <div key={t.name} className="treat-card">
                <span style={{ fontSize: '20px', color: '#c9a96e', display: 'block', marginBottom: '1rem' }}>{t.icon}</span>
                <h3 className="display-font" style={{ fontSize: '20px', fontWeight: 600, color: '#1a2744', marginBottom: '6px' }}>{t.name}</h3>
                <p className="body-font" style={{ fontSize: '13px', color: '#6b7280', lineHeight: 1.6, marginBottom: '1rem' }}>{t.description}</p>
                <p className="body-font" style={{ fontSize: '15px', fontWeight: 500, color: '#c9a96e' }}>
                  Desde RD${t.price.toLocaleString('es-DO')}
                </p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* QUIÉNES SOMOS */}
      <section id="nosotros" style={{ padding: '6rem 2rem', background: '#1a2744' }}>
        <div style={{ maxWidth: '1100px', margin: '0 auto', display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '5rem', alignItems: 'center' }}>
          <div>
            <span className="section-tag">Nuestro equipo</span>
            <h2 className="display-font" style={{ fontSize: '44px', fontWeight: 300, color: '#faf9f7', marginBottom: '1.5rem' }}>Quiénes somos</h2>
            <p className="body-font" style={{ fontSize: '15px', color: '#a8b4cc', lineHeight: 1.9, marginBottom: '1.5rem' }}>
              En Coolchandeds llevamos más de 15 años dedicados a transformar sonrisas con los más altos estándares de calidad, tecnología de vanguardia y un trato humano y cálido.
            </p>
            <p className="body-font" style={{ fontSize: '15px', color: '#a8b4cc', lineHeight: 1.9 }}>
              Contamos con especialistas certificados en cada área de la odontología, comprometidos con tu bienestar y comodidad en cada visita.
            </p>
          </div>
          <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
            {team.map(m => (
              <div key={m.name} style={{ display: 'flex', alignItems: 'center', gap: '1rem', background: 'rgba(255,255,255,0.05)', border: '0.5px solid rgba(201,169,110,0.2)', borderRadius: '4px', padding: '1.25rem' }}>
                <div style={{ width: '48px', height: '48px', borderRadius: '50%', background: '#c9a96e', display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0 }}>
                  <span className="body-font" style={{ fontSize: '14px', fontWeight: 500, color: 'white' }}>{m.initials}</span>
                </div>
                <div>
                  <p className="display-font" style={{ fontSize: '18px', fontWeight: 600, color: '#faf9f7' }}>{m.name}</p>
                  <p className="body-font" style={{ fontSize: '12px', color: '#a8b4cc' }}>{m.role}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* GALERÍA */}
      <section id="galeria" style={{ padding: '6rem 2rem', background: '#f5f3ef' }}>
        <div style={{ maxWidth: '1100px', margin: '0 auto' }}>
          <div style={{ textAlign: 'center', marginBottom: '4rem' }}>
            <span className="section-tag">Resultados reales</span>
            <h2 className="display-font" style={{ fontSize: '44px', fontWeight: 300, color: '#1a2744' }}>Antes y después</h2>
          </div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '1.5rem' }}>
            {gallery.map(g => (
              <div key={g.label} style={{ background: 'white', border: '0.5px solid #e8e4dc', borderRadius: '4px', overflow: 'hidden' }}>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', height: '180px' }}>
                  <div style={{ background: g.before, display: 'flex', alignItems: 'flex-end', padding: '8px' }}>
                    <span className="body-font" style={{ fontSize: '10px', letterSpacing: '1px', color: '#6b7280', textTransform: 'uppercase' }}>Antes</span>
                  </div>
                  <div style={{ background: g.after, display: 'flex', alignItems: 'flex-end', padding: '8px' }}>
                    <span className="body-font" style={{ fontSize: '10px', letterSpacing: '1px', color: '#6b7280', textTransform: 'uppercase' }}>Después</span>
                  </div>
                </div>
                <div style={{ padding: '1rem' }}>
                  <p className="display-font" style={{ fontSize: '16px', fontWeight: 600, color: '#1a2744' }}>{g.label}</p>
                </div>
              </div>
            ))}
          </div>
          <p className="body-font" style={{ textAlign: 'center', fontSize: '12px', color: '#9ca3af', marginTop: '2rem' }}>
            * Resultados reales de pacientes de Coolchandeds. Los resultados pueden variar.
          </p>
        </div>
      </section>

      {/* AGENDAR CITA */}
      <section id="cita" style={{ padding: '6rem 2rem', background: '#faf9f7' }}>
        <div style={{ maxWidth: '560px', margin: '0 auto' }}>
          <div style={{ textAlign: 'center', marginBottom: '3rem' }}>
            <span className="section-tag">Reserva tu espacio</span>
            <h2 className="display-font" style={{ fontSize: '44px', fontWeight: 300, color: '#1a2744' }}>Agenda tu cita</h2>
          </div>
          {submitted ? (
            <div style={{ textAlign: 'center', padding: '3rem', background: 'white', border: '0.5px solid #e8e4dc', borderRadius: '4px' }}>
              <span style={{ fontSize: '32px', display: 'block', marginBottom: '1rem' }}>✦</span>
              <p className="display-font" style={{ fontSize: '24px', color: '#1a2744', marginBottom: '8px' }}>¡Solicitud recibida!</p>
              <p className="body-font" style={{ fontSize: '14px', color: '#6b7280' }}>Nos comunicaremos contigo para confirmar tu cita.</p>
            </div>
          ) : (
            <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '1rem', background: 'white', border: '0.5px solid #e8e4dc', borderRadius: '4px', padding: '2.5rem' }}>
              <div>
                <label className="body-font" style={{ fontSize: '12px', letterSpacing: '1px', textTransform: 'uppercase', color: '#6b7280', display: 'block', marginBottom: '6px' }}>Nombre completo</label>
                <input className="form-input" type="text" placeholder="Tu nombre" required value={formData.name} onChange={e => setFormData({ ...formData, name: e.target.value })} />
              </div>
              <div>
                <label className="body-font" style={{ fontSize: '12px', letterSpacing: '1px', textTransform: 'uppercase', color: '#6b7280', display: 'block', marginBottom: '6px' }}>Teléfono</label>
                <input className="form-input" type="tel" placeholder="809-000-0000" required value={formData.phone} onChange={e => setFormData({ ...formData, phone: e.target.value })} />
              </div>
              <div>
                <label className="body-font" style={{ fontSize: '12px', letterSpacing: '1px', textTransform: 'uppercase', color: '#6b7280', display: 'block', marginBottom: '6px' }}>Tratamiento de interés</label>
                <select className="form-input" required value={formData.treatment} onChange={e => setFormData({ ...formData, treatment: e.target.value })}>
                  <option value="">Selecciona un tratamiento</option>
                  {treatments.map(t => <option key={t.name} value={t.name}>{t.name}</option>)}
                </select>
              </div>
              <div>
                <label className="body-font" style={{ fontSize: '12px', letterSpacing: '1px', textTransform: 'uppercase', color: '#6b7280', display: 'block', marginBottom: '6px' }}>Fecha preferida</label>
                <input className="form-input" type="date" required value={formData.date} onChange={e => setFormData({ ...formData, date: e.target.value })} />
              </div>
              <button className="btn-gold" type="submit" style={{ marginTop: '0.5rem' }}>Solicitar cita</button>
            </form>
          )}
        </div>
      </section>

      {/* CONTACTO */}
      <section id="contacto" style={{ padding: '6rem 2rem', background: '#1a2744' }}>
        <div style={{ maxWidth: '1100px', margin: '0 auto', display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '4rem', alignItems: 'center' }}>
          <div>
            <span className="section-tag">Estamos aquí para ti</span>
            <h2 className="display-font" style={{ fontSize: '44px', fontWeight: 300, color: '#faf9f7', marginBottom: '2rem' }}>Contáctanos</h2>
            <div style={{ display: 'flex', flexDirection: 'column', gap: '1.25rem' }}>
              {[
                ['📍', 'Dirección', 'Av. Winston Churchill #45, Santo Domingo'],
                ['📞', 'Teléfono', '(809) 123-4567'],
                ['✉️', 'Email', 'info@coolchandeds.com'],
                ['🕐', 'Horario', 'Lun–Vie 8am–6pm · Sáb 8am–1pm'],
              ].map(([icon, label, value]) => (
                <div key={label} style={{ display: 'flex', gap: '1rem', alignItems: 'flex-start' }}>
                  <span style={{ fontSize: '16px', marginTop: '2px' }}>{icon}</span>
                  <div>
                    <p className="body-font" style={{ fontSize: '11px', letterSpacing: '1.5px', textTransform: 'uppercase', color: '#c9a96e', marginBottom: '2px' }}>{label}</p>
                    <p className="body-font" style={{ fontSize: '14px', color: '#a8b4cc' }}>{value}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>
          <div style={{ textAlign: 'center' }}>
            <p className="display-font" style={{ fontSize: '28px', fontWeight: 300, color: '#faf9f7', marginBottom: '1rem' }}>¿Prefieres escribirnos?</p>
            <p className="body-font" style={{ fontSize: '14px', color: '#a8b4cc', marginBottom: '2rem', lineHeight: 1.7 }}>Chatea con nosotros directamente por WhatsApp y te responderemos de inmediato.</p>
            <a href={whatsappUrl} target="_blank" rel="noopener noreferrer" style={{ textDecoration: 'none' }}>
              <button className="btn-gold" style={{ padding: '16px 40px', fontSize: '14px' }}>
                💬 Escribir por WhatsApp
              </button>
            </a>
          </div>
        </div>
      </section>

      {/* FOOTER */}
      <footer style={{ background: '#111827', padding: '2rem', textAlign: 'center' }}>
        <p className="body-font" style={{ fontSize: '12px', color: '#4b5563', letterSpacing: '1px' }}>
          © 2025 Coolchandeds · Todos los derechos reservados
        </p>
      </footer>
    </div>
  );
}