import React, { useState, useEffect } from 'react';
import { API_BASE_URL, FRONTEND_VERSION } from './config/version';
import { 
  Laptop, 
  Package, 
  LayoutDashboard, 
  Wrench, 
  ShoppingCart, 
  Menu, 
  User,
  ShieldCheck,
  Boxes,
  Download,
  Search,
  History,
  AlertTriangle
} from 'lucide-react';

const TIPOS_EQUIPAMENTO = [
  { value: 'NOTEBOOK', label: 'Notebook' },
  { value: 'DESKTOP', label: 'Desktop' },
  { value: 'MONITOR', label: 'Monitor' },
  { value: 'IMPRESSORA', label: 'Impressora' },
  { value: 'CELULAR', label: 'Celular' },
  { value: 'OUTRO', label: 'Outro' },
];

const LABEL_CAMPO: Record<string, string> = {
  usuario_responsavel: 'Responsável',
  setor: 'Setor',
  status: 'Status',
  localizacao: 'Localização',
};

const formAtivoVazio = () => ({
  tipo: 'NOTEBOOK', equipamento: '', responsavel: '', setor: '', localizacao: '',
  status: 'EM_USO', data_aquisicao: '', data_garantia: '',
  processador: '', memoria_ram: '', armazenamento: '', placa_grafica: '', observacoes: ''
});

interface Ativo {
  id: number;
  patrimonio: string;
  tipo?: string;
  equipamento: string;
  usuario_responsavel?: string;
  responsavel?: string;
  setor: string;
  localizacao?: string;
  status: string;
  data_aquisicao?: string;
  data_garantia?: string;
  processador?: string;
  memoria_ram?: string;
  armazenamento?: string;
  observacoes?: string;
  placa_grafica?: string;
}

interface HistoricoAtivo {
  id: number;
  ativo_id: number;
  campo: string;
  valor_anterior?: string;
  valor_novo?: string;
  data_alteracao: string;
}

interface ItemEstoque {
  id: number;
  item: string;
  quantidade: number;
  estoque_minimo?: number;
  alerta_reposicao?: boolean;
  descricao?: string;
}

interface HistoricoEstoque {
  id: number;
  item_id: number;
  tipo: string;
  quantidade_alterada: number;
  justificativa: string;
  data_movimentacao: string;
}

interface DashboardResumo {
  total_ativos: number;
  ativos_por_status: Record<string, number>;
  ativos_por_tipo: Record<string, number>;
  garantias_vencidas: number;
  total_itens_estoque: number;
  alertas_reposicao: number;
  itens_estoque_baixo: string[];
}

type AbaType = 'dashboard' | 'ativos' | 'estoque' | 'manutencao' | 'compras';

export default function App() {
  const [abaAtiva, setAbaAtiva] = useState<AbaType>('dashboard');

  const [ativos, setAtivos] = useState<Ativo[]>([]);
  const [loadingAtivos, setLoadingAtivos] = useState(true);
  const [editandoAtivo, setEditandoAtivo] = useState<Ativo | null>(null);
  const [ativoForm, setAtivoForm] = useState(formAtivoVazio());

  const [estoque, setEstoque] = useState<ItemEstoque[]>([]);
  const [loadingEstoque, setLoadingEstoque] = useState(true);
  const [editandoEstoque, setEditandoEstoque] = useState<ItemEstoque | null>(null);
  const [estoqueForm, setEstoqueForm] = useState({
    nome: '', quantidade: 0, descricao: ''
  });

  const [backendVersion, setBackendVersion] = useState<string | null>(null);

  const [buscaAtivo, setBuscaAtivo] = useState('');
  const [filtroStatusAtivo, setFiltroStatusAtivo] = useState('');
  const [filtroSetorAtivo, setFiltroSetorAtivo] = useState('');
  const [filtroTipoAtivo, setFiltroTipoAtivo] = useState('');

  const [historicoAtivo, setHistoricoAtivo] = useState<HistoricoAtivo[]>([]);
  const [ativoHistorico, setAtivoHistorico] = useState<Ativo | null>(null);

  const [buscaEstoque, setBuscaEstoque] = useState('');
  const [filtroAlertaEstoque, setFiltroAlertaEstoque] = useState('');

  const [resumoDashboard, setResumoDashboard] = useState<DashboardResumo | null>(null);
  const [historicoEstoque, setHistoricoEstoque] = useState<HistoricoEstoque[]>([]);
  const [mostrarHistoricoEstoque, setMostrarHistoricoEstoque] = useState(false);
  const [erroApi, setErroApi] = useState<string | null>(null);

  useEffect(() => {
    fetch(`${API_BASE_URL}/version`)
      .then(res => res.ok ? res.json() : null)
      .then(data => setBackendVersion(data?.backend ?? null))
      .catch(() => setBackendVersion(null));
  }, []);

  const carregarAtivos = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/ativos/`);
      if (response.ok) {
        setAtivos(await response.json());
      } else {
        setErroApi('Não foi possível carregar os ativos.');
      }
    } catch (err) {
      console.error(err);
      setErroApi('API indisponível — verifique se o backend está rodando.');
    } finally { setLoadingAtivos(false); }
  };

  const carregarEstoque = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/estoque/`);
      if (response.ok) {
        setEstoque(await response.json());
      } else {
        setErroApi('Não foi possível carregar o estoque.');
      }
    } catch (err) {
      console.error(err);
      setErroApi('API indisponível — verifique se o backend está rodando.');
    } finally { setLoadingEstoque(false); }
  };

  const carregarDashboard = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/dashboard/resumo`);
      if (response.ok) setResumoDashboard(await response.json());
    } catch (err) { console.error(err); }
  };

  const carregarHistoricoEstoque = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/estoque/historico/geral`);
      if (response.ok) {
        setHistoricoEstoque(await response.json());
        setMostrarHistoricoEstoque(true);
      }
    } catch (err) { console.error(err); }
  };

  useEffect(() => {
    carregarAtivos();
    carregarEstoque();
    carregarDashboard();
  }, []);

  const handleAtivoSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const dadosParaEnviar = {
      tipo: ativoForm.tipo,
      equipamento: ativoForm.equipamento,
      usuario_responsavel: ativoForm.responsavel,
      setor: ativoForm.setor,
      localizacao: ativoForm.localizacao.trim() || null,
      status: ativoForm.status,
      data_aquisicao: ativoForm.data_aquisicao || null,
      data_garantia: ativoForm.data_garantia || null,
      processador: ativoForm.processador.trim() || null,
      memoria_ram: ativoForm.memoria_ram.trim() || null,
      armazenamento: ativoForm.armazenamento.trim() || null,
      observacoes: ativoForm.observacoes.trim() || null,
      placa_grafica: ativoForm.placa_grafica.trim() || null,
    };

    try {
      const url = editandoAtivo ? `${API_BASE_URL}/api/v1/ativos/${editandoAtivo.id}` : `${API_BASE_URL}/api/v1/ativos/`;
      const method = editandoAtivo ? 'PUT' : 'POST';

      const response = await fetch(url, {
        method: method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(dadosParaEnviar)
      });
      if (response.ok) {
        alert(editandoAtivo ? "Computador atualizado com sucesso!" : "Computador cadastrado com sucesso!");
        setAtivoForm(formAtivoVazio());
        setEditandoAtivo(null);
        carregarAtivos();
        carregarDashboard();
      } else {
        const erro = await response.json();
        alert("Erro: " + (erro.detail || JSON.stringify(erro)));
      }
    } catch (err) { console.error(err); }
  };

  const deletarAtivo = async (id: number) => {
    if(!confirm("Tem certeza que deseja remover esta máquina?")) return;
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/ativos/${id}`, { method: 'DELETE' });
      if (response.ok) {
        alert("Máquina removida!");
        carregarAtivos();
        carregarDashboard();
      }
    } catch (err) { console.error(err); }
  };

  const iniciarEdicaoAtivo = (ativo: Ativo) => {
    setEditandoAtivo(ativo);
    setAtivoForm({
      tipo: ativo.tipo || 'NOTEBOOK',
      equipamento: ativo.equipamento,
      responsavel: ativo.usuario_responsavel || ativo.responsavel || '',
      setor: ativo.setor,
      localizacao: ativo.localizacao || '',
      status: ativo.status,
      data_aquisicao: ativo.data_aquisicao || '',
      data_garantia: ativo.data_garantia || '',
      processador: ativo.processador || '',
      memoria_ram: ativo.memoria_ram || '',
      armazenamento: ativo.armazenamento || '',
      placa_grafica: ativo.placa_grafica || '',
      observacoes: ativo.observacoes || ''
    });
  };

  const verHistoricoAtivo = async (ativo: Ativo) => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/ativos/${ativo.id}/historico`);
      if (response.ok) {
        setHistoricoAtivo(await response.json());
        setAtivoHistorico(ativo);
      }
    } catch (err) { console.error(err); }
  };

  const garantiaExpirada = (data?: string) => data ? new Date(data) < new Date() : false;

  const handleEstoqueSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (editandoEstoque) {
        const response = await fetch(`${API_BASE_URL}/api/v1/estoque/${editandoEstoque.id}/quantidade`, {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            quantidade: estoqueForm.quantidade,
            justificativa: "Ajuste manual via painel"
          })
        });
        if (response.ok) {
          alert("Quantidade atualizada com sucesso!");
          setEstoqueForm({ nome: '', quantidade: 0, descricao: '' });
          setEditandoEstoque(null);
          carregarEstoque();
          carregarDashboard();
        }
      } else {
        const dadosEstoque = {
          item: estoqueForm.nome,
          quantidade: estoqueForm.quantidade,
          descricao: estoqueForm.descricao.trim() || null
        };
        const response = await fetch(`${API_BASE_URL}/api/v1/estoque/`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(dadosEstoque)
        });
        if (response.ok) {
          alert("Item adicionado ao estoque!");
          setEstoqueForm({ nome: '', quantidade: 0, descricao: '' });
          carregarEstoque();
          carregarDashboard();
        } else {
          const erroJson = await response.json();
          alert("Erro no Estoque: " + JSON.stringify(erroJson.detail || erroJson));
        }
      }
    } catch (err) { console.error(err); }
  };

  const deletarEstoque = async (id: number) => {
    if(!confirm("Tem certeza que deseja remover este item do almoxarifado?")) return;
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/estoque/${id}`, { method: 'DELETE' });
      if (response.ok) {
        alert("Insumo removido do estoque!");
        carregarEstoque();
        carregarDashboard();
      }
    } catch (err) { console.error(err); }
  };

  const exportarCsv = (tipo: 'ativos' | 'estoque') => {
    const params = new URLSearchParams();
    if (tipo === 'ativos') {
      if (buscaAtivo) params.set('q', buscaAtivo);
      if (filtroStatusAtivo) params.set('status', filtroStatusAtivo);
      if (filtroSetorAtivo) params.set('setor', filtroSetorAtivo);
      if (filtroTipoAtivo) params.set('tipo', filtroTipoAtivo);
      window.open(`${API_BASE_URL}/api/v1/ativos/export?${params}`, '_blank');
    } else {
      if (buscaEstoque) params.set('q', buscaEstoque);
      if (filtroAlertaEstoque === 'baixo') params.set('alerta_reposicao', 'true');
      window.open(`${API_BASE_URL}/api/v1/estoque/export?${params}`, '_blank');
    }
  };

  const ativosFiltrados = ativos.filter(a => {
    if (buscaAtivo) {
      const termo = buscaAtivo.toLowerCase();
      const campos = [a.patrimonio, a.equipamento, a.usuario_responsavel, a.responsavel, a.setor];
      if (!campos.some(v => v?.toLowerCase().includes(termo))) return false;
    }
    if (filtroStatusAtivo && a.status !== filtroStatusAtivo) return false;
    if (filtroSetorAtivo && !a.setor.toLowerCase().includes(filtroSetorAtivo.toLowerCase())) return false;
    if (filtroTipoAtivo && a.tipo !== filtroTipoAtivo) return false;
    return true;
  });

  const estoqueFiltrado = estoque.filter(item => {
    if (buscaEstoque) {
      const termo = buscaEstoque.toLowerCase();
      if (!item.item.toLowerCase().includes(termo) && !item.descricao?.toLowerCase().includes(termo)) return false;
    }
    if (filtroAlertaEstoque === 'baixo' && !item.alerta_reposicao) return false;
    if (filtroAlertaEstoque === 'ok' && item.alerta_reposicao) return false;
    return true;
  });

  const alertasEstoque = estoque.filter(i => i.alerta_reposicao).length;
  const ativosGarantiaVencida = ativos.filter(a => garantiaExpirada(a.data_garantia));

  const cardStyle = { backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '12px', padding: '20px' };

  // Mapeia o rótulo amigável da seção ativa no Header
  const getTituloAba = () => {
    switch(abaAtiva) {
      case 'dashboard': return 'Dashboard Executivo';
      case 'ativos': return 'Inventário de Máquinas';
      case 'estoque': return 'Almoxarifado & Consumíveis';
      case 'manutencao': return 'Ordens de Serviço';
      case 'compras': return 'Solicitações de Compra';
      default: return 'SIGAT';
    }
  };

  return (
    <div style={{ display: 'flex', minHeight: '100vh', backgroundColor: '#0f1115', color: '#e1e1e6', fontFamily: 'Inter, system-ui, sans-serif' }}>
      
      {/* SIDEBAR */}
      <aside style={{ width: '260px', backgroundColor: '#13151a', borderRight: '1px solid #1f232b', display: 'flex', flexDirection: 'column', padding: '24px 16px' }}>
        
        {/* LOGO HEADER */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '12px', padding: '0 8px 24px 8px', borderBottom: '1px solid #1f232b', marginBottom: '24px' }}>
          <div style={{ padding: '8px', borderRadius: '10px', background: 'linear-gradient(135deg, #4f46e5, #06b6d4)', display: 'grid', placeItems: 'center' }}>
            <Boxes size={20} color="#fff" />
          </div>
          <div>
            <h1 style={{ fontSize: '18px', fontWeight: 'bold', color: '#fff', margin: 0, letterSpacing: '0.5px' }}>SIGAT</h1>
            <span style={{ fontSize: '11px', color: '#64748b', fontWeight: '500' }}>Gestão de Ativos</span>
          </div>
        </div>

        {/* NAVEGAÇÃO INTERNA */}
        <nav style={{ display: 'flex', flexDirection: 'column', gap: '6px', flex: 1 }}>
          <button onClick={() => setAbaAtiva('dashboard')} style={{
            display: 'flex', alignItems: 'center', gap: '12px', width: '100%', padding: '12px', border: 'none', borderRadius: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: '500', transition: 'all 0.2s',
            backgroundColor: abaAtiva === 'dashboard' ? '#1e222b' : 'transparent', color: abaAtiva === 'dashboard' ? '#38bdf8' : '#94a3b8'
          }}>
            <LayoutDashboard size={18} /> Dashboard
          </button>

          <button onClick={() => setAbaAtiva('ativos')} style={{
            display: 'flex', alignItems: 'center', gap: '12px', width: '100%', padding: '12px', border: 'none', borderRadius: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: '500', transition: 'all 0.2s',
            backgroundColor: abaAtiva === 'ativos' ? '#1e222b' : 'transparent', color: abaAtiva === 'ativos' ? '#38bdf8' : '#94a3b8'
          }}>
            <Laptop size={18} /> Ativos (Máquinas)
          </button>

          <button onClick={() => setAbaAtiva('estoque')} style={{
            display: 'flex', alignItems: 'center', gap: '12px', width: '100%', padding: '12px', border: 'none', borderRadius: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: '500', transition: 'all 0.2s',
            backgroundColor: abaAtiva === 'estoque' ? '#1e222b' : 'transparent', color: abaAtiva === 'estoque' ? '#38bdf8' : '#94a3b8'
          }}>
            <Package size={18} /> Estoque
          </button>

          <button onClick={() => setAbaAtiva('manutencao')} style={{
            display: 'flex', alignItems: 'center', gap: '12px', width: '100%', padding: '12px', border: 'none', borderRadius: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: '500', transition: 'all 0.2s',
            backgroundColor: abaAtiva === 'manutencao' ? '#1e222b' : 'transparent', color: abaAtiva === 'manutencao' ? '#94a3b8' : '#94a3b8'
          }}>
            <Wrench size={18} /> Manutenção
          </button>

          <button onClick={() => setAbaAtiva('compras')} style={{
            display: 'flex', alignItems: 'center', gap: '12px', width: '100%', padding: '12px', border: 'none', borderRadius: '8px', cursor: 'pointer', fontSize: '14px', fontWeight: '500', transition: 'all 0.2s',
            backgroundColor: abaAtiva === 'compras' ? '#1e222b' : 'transparent', color: abaAtiva === 'compras' ? '#94a3b8' : '#94a3b8'
          }}>
            <ShoppingCart size={18} /> Compras
          </button>
        </nav>

        {/* SIDEBAR FOOTER COM PERFIL LOGADO */}
        <div style={{ marginTop: 'auto', display: 'flex', alignItems: 'center', gap: '12px', padding: '16px 8px 0 8px', borderTop: '1px solid #1f232b' }}>
          <div style={{ width: '36px', height: '36px', borderRadius: '50%', backgroundColor: '#1e293b', display: 'grid', placeItems: 'center', color: '#38bdf8' }}>
            <User size={18} />
          </div>
          <div>
            <div style={{ fontSize: '13px', fontWeight: '600', color: '#fff' }}>Vinícius</div>
            <div style={{ fontSize: '11px', color: '#64748b', display: 'flex', alignItems: 'center', gap: '4px' }}>
              <ShieldCheck size={12} color="#10b981" /> Administrador
            </div>
          </div>
        </div>
      </aside>

      {/* ÁREA DE CONTEÚDO PRINCIPAL (DIREITA) */}
      <div style={{ flex: 1, display: 'flex', flexDirection: 'column' }}>
        
        {/* TOP BAR / HEADER COMPACTO */}
        <header style={{ height: '70px', backgroundColor: '#13151a', borderBottom: '1px solid #1f232b', display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '0 32px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
            <Menu size={20} color="#64748b" style={{ cursor: 'pointer' }} />
            <span style={{ fontSize: '18px', fontWeight: '600', color: '#fff' }}>{getTituloAba()}</span>
          </div>
          <div style={{ fontSize: '13px', color: '#64748b', fontWeight: '500' }}>
            SIGAT v{FRONTEND_VERSION}
            {backendVersion ? ` · API v${backendVersion}` : ' · API indisponível'}
          </div>
        </header>

        {/* VISÕES INTERNAS */}
        <main style={{ flex: 1, padding: '32px', overflowY: 'auto' }}>

          {erroApi && (
            <div style={{ display: 'flex', alignItems: 'center', gap: '10px', padding: '14px 18px', marginBottom: '24px', borderRadius: '8px', backgroundColor: '#451a1a', border: '1px solid #7f1d1d', color: '#fca5a5', fontSize: '14px' }}>
              <AlertTriangle size={18} />
              {erroApi}
            </div>
          )}

          {/* ABA: DASHBOARD */}
          {abaAtiva === 'dashboard' && (
            <div>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '16px', marginBottom: '28px' }}>
                {[
                  { label: 'Total de Ativos', valor: resumoDashboard?.total_ativos ?? ativos.length, cor: '#38bdf8' },
                  { label: 'Em Uso', valor: resumoDashboard?.ativos_por_status?.EM_USO ?? ativos.filter(a => a.status === 'EM_USO').length, cor: '#10b981' },
                  { label: 'Alertas Estoque', valor: resumoDashboard?.alertas_reposicao ?? alertasEstoque, cor: '#f59e0b' },
                  { label: 'Garantias Vencidas', valor: resumoDashboard?.garantias_vencidas ?? ativosGarantiaVencida.length, cor: '#ef4444' },
                ].map(card => (
                  <div key={card.label} style={cardStyle}>
                    <div style={{ fontSize: '12px', color: '#64748b', marginBottom: '6px', fontWeight: '500' }}>{card.label}</div>
                    <div style={{ fontSize: '32px', fontWeight: '700', color: card.cor }}>{card.valor}</div>
                  </div>
                ))}
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px' }}>
                <div style={cardStyle}>
                  <h4 style={{ margin: '0 0 16px', color: '#fff', fontSize: '15px' }}>Ativos por tipo</h4>
                  {Object.entries(resumoDashboard?.ativos_por_tipo ?? ativos.reduce((acc, a) => {
                    const t = a.tipo || 'OUTRO';
                    acc[t] = (acc[t] || 0) + 1;
                    return acc;
                  }, {} as Record<string, number>)).map(([tipo, qtd]) => (
                    <div key={tipo} style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 0', borderBottom: '1px solid #1f232b', fontSize: '14px' }}>
                      <span style={{ color: '#94a3b8' }}>{TIPOS_EQUIPAMENTO.find(t => t.value === tipo)?.label ?? tipo}</span>
                      <span style={{ color: '#fff', fontWeight: '600' }}>{qtd}</span>
                    </div>
                  ))}
                  {(resumoDashboard?.total_ativos ?? ativos.length) === 0 && (
                    <p style={{ color: '#64748b', fontSize: '14px', margin: 0 }}>Nenhum ativo cadastrado.</p>
                  )}
                </div>

                <div style={cardStyle}>
                  <h4 style={{ margin: '0 0 16px', color: '#fff', fontSize: '15px' }}>Itens com estoque baixo</h4>
                  {(resumoDashboard?.itens_estoque_baixo ?? estoque.filter(i => i.alerta_reposicao).map(i => i.item)).length === 0 ? (
                    <p style={{ color: '#10b981', fontSize: '14px', margin: 0 }}>Tudo OK — nenhum alerta.</p>
                  ) : (
                    (resumoDashboard?.itens_estoque_baixo ?? estoque.filter(i => i.alerta_reposicao).map(i => i.item)).map(item => (
                      <div key={item} style={{ display: 'flex', alignItems: 'center', gap: '8px', padding: '8px 0', borderBottom: '1px solid #1f232b', fontSize: '14px', color: '#fbbf24' }}>
                        <AlertTriangle size={14} /> {item}
                      </div>
                    ))
                  )}
                </div>
              </div>

              {ativosGarantiaVencida.length > 0 && (
                <div style={{ ...cardStyle, marginTop: '20px' }}>
                  <h4 style={{ margin: '0 0 16px', color: '#ef4444', fontSize: '15px' }}>Garantias vencidas</h4>
                  {ativosGarantiaVencida.map(a => (
                    <div key={a.id} style={{ display: 'flex', justifyContent: 'space-between', padding: '8px 0', borderBottom: '1px solid #1f232b', fontSize: '14px' }}>
                      <span style={{ color: '#e2e8f0' }}>{a.patrimonio} — {a.equipamento}</span>
                      <span style={{ color: '#64748b' }}>{a.data_garantia}</span>
                    </div>
                  ))}
                </div>
              )}

              <div style={{ display: 'flex', gap: '12px', marginTop: '24px' }}>
                <button onClick={() => setAbaAtiva('ativos')} style={{ padding: '10px 20px', backgroundColor: '#3b82f6', border: 'none', borderRadius: '6px', color: '#fff', cursor: 'pointer', fontWeight: '600' }}>Ver Ativos</button>
                <button onClick={() => setAbaAtiva('estoque')} style={{ padding: '10px 20px', backgroundColor: '#1e293b', border: '1px solid #334155', borderRadius: '6px', color: '#94a3b8', cursor: 'pointer', fontWeight: '500' }}>Ver Estoque</button>
              </div>
            </div>
          )}
          
          {/* ABA 1: MAQUINAS */}
          {abaAtiva === 'ativos' && (
            <div>
              <form onSubmit={handleAtivoSubmit} style={{ backgroundColor: '#13151a', padding: '25px', borderRadius: '12px', border: '1px solid #1f232b', marginBottom: '35px' }}>
                <h3 style={{ color: '#38bdf8', marginTop: 0, marginBottom: '5px', fontSize: '20px', fontWeight: '600' }}>{editandoAtivo ? "📝 Editar Máquina" : "Cadastrar Nova Máquina"}</h3>
                <p style={{ fontSize: '12px', color: '#64748b', marginBottom: '20px' }}>* O código de patrimônio será gerenciado pelo servidor.</p>

                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '20px', marginBottom: '20px' }}>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Tipo de Equipamento:</label>
                    <select value={ativoForm.tipo} onChange={e => setAtivoForm({...ativoForm, tipo: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }}>
                      {TIPOS_EQUIPAMENTO.map(t => <option key={t.value} value={t.value}>{t.label}</option>)}
                    </select>
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Modelo do Equipamento:</label>
                    <input type="text" value={ativoForm.equipamento} onChange={e => setAtivoForm({...ativoForm, equipamento: e.target.value})} required style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Usuário Atual (Dono):</label>
                    <input type="text" value={ativoForm.responsavel} onChange={e => setAtivoForm({...ativoForm, responsavel: e.target.value})} required style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Setor:</label>
                    <input type="text" value={ativoForm.setor} onChange={e => setAtivoForm({...ativoForm, setor: e.target.value})} required style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Localização (sala/andar):</label>
                    <input type="text" value={ativoForm.localizacao} onChange={e => setAtivoForm({...ativoForm, localizacao: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Status:</label>
                    <select value={ativoForm.status} onChange={e => setAtivoForm({...ativoForm, status: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }}>
                      <option value="EM_USO">Em Uso</option>
                      <option value="DISPONIVEL">Disponível</option>
                      <option value="MANUTENCAO">Manutenção</option>
                    </select>
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Data de Aquisição:</label>
                    <input type="date" value={ativoForm.data_aquisicao} onChange={e => setAtivoForm({...ativoForm, data_aquisicao: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Fim da Garantia:</label>
                    <input type="date" value={ativoForm.data_garantia} onChange={e => setAtivoForm({...ativoForm, data_garantia: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                </div>

                <h4 style={{ color: '#38bdf8', fontSize: '15px', marginBottom: '15px', borderBottom: '1px solid #1f232b', paddingBottom: '5px', fontWeight: '500' }}>🔧 Especificações de Hardware</h4>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '25px' }}>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Processador:</label>
                    <input type="text" value={ativoForm.processador || ''} onChange={e => setAtivoForm({...ativoForm, processador: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Memória RAM:</label>
                    <input type="text" value={ativoForm.memoria_ram || ''} onChange={e => setAtivoForm({...ativoForm, memoria_ram: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Armazenamento:</label>
                    <input type="text" value={ativoForm.armazenamento || ''} onChange={e => setAtivoForm({...ativoForm, armazenamento: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Placa Gráfica:</label>
                    <input type="text" value={ativoForm.placa_grafica || ''} onChange={e => setAtivoForm({...ativoForm, placa_grafica: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                </div>

                <div style={{ marginBottom: '20px' }}>
                  <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Componentes Adicionais / Observações:</label>
                  <textarea value={ativoForm.observacoes} onChange={e => setAtivoForm({...ativoForm, observacoes: e.target.value})} rows={3} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                </div>

                <button type="submit" style={{ padding: '12px 24px', backgroundColor: '#3b82f6', color: '#fff', border: 'none', borderRadius: '6px', cursor: 'pointer', fontWeight: '600', marginRight: '10px' }}>
                  {editandoAtivo ? "Salvar Alterações" : "Salvar Computador"}
                </button>
                {editandoAtivo && (
                  <button type="button" onClick={() => { setEditandoAtivo(null); setAtivoForm(formAtivoVazio()); }} style={{ padding: '12px 24px', backgroundColor: '#475569', color: '#fff', border: 'none', borderRadius: '6px', cursor: 'pointer' }}>Cancelar</button>
                )}
              </form>

              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px', flexWrap: 'wrap', gap: '12px' }}>
                <h3 style={{ color: '#ffffff', fontSize: '20px', margin: 0, fontWeight: '600' }}>
                  Inventário Cadastrado {ativosFiltrados.length !== ativos.length && `(${ativosFiltrados.length}/${ativos.length})`}
                </h3>
                <button onClick={() => exportarCsv('ativos')} style={{ display: 'flex', alignItems: 'center', gap: '6px', padding: '8px 14px', backgroundColor: '#1e293b', color: '#38bdf8', border: '1px solid #334155', borderRadius: '6px', cursor: 'pointer', fontSize: '13px' }}>
                  <Download size={14} /> Exportar CSV
                </button>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr 1fr 1fr', gap: '12px', marginBottom: '20px' }}>
                <div style={{ position: 'relative' }}>
                  <Search size={16} color="#64748b" style={{ position: 'absolute', left: '10px', top: '50%', transform: 'translateY(-50%)' }} />
                  <input type="text" placeholder="Buscar patrimônio, equipamento, responsável..." value={buscaAtivo} onChange={e => setBuscaAtivo(e.target.value)} style={{ width: '100%', padding: '10px 10px 10px 36px', backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                </div>
                <select value={filtroTipoAtivo} onChange={e => setFiltroTipoAtivo(e.target.value)} style={{ padding: '10px', backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff' }}>
                  <option value="">Todos os tipos</option>
                  {TIPOS_EQUIPAMENTO.map(t => <option key={t.value} value={t.value}>{t.label}</option>)}
                </select>
                <select value={filtroStatusAtivo} onChange={e => setFiltroStatusAtivo(e.target.value)} style={{ padding: '10px', backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff' }}>
                  <option value="">Todos os status</option>
                  <option value="EM_USO">Em Uso</option>
                  <option value="DISPONIVEL">Disponível</option>
                  <option value="MANUTENCAO">Manutenção</option>
                </select>
                <input type="text" placeholder="Filtrar setor..." value={filtroSetorAtivo} onChange={e => setFiltroSetorAtivo(e.target.value)} style={{ padding: '10px', backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
              </div>

              {ativoHistorico && (
                <div style={{ backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '12px', padding: '20px', marginBottom: '20px' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
                    <h4 style={{ margin: 0, color: '#38bdf8', fontSize: '16px' }}>
                      <History size={16} style={{ display: 'inline', marginRight: '6px' }} />
                      Histórico — {ativoHistorico.patrimonio}
                    </h4>
                    <button onClick={() => { setAtivoHistorico(null); setHistoricoAtivo([]); }} style={{ background: 'none', border: 'none', color: '#64748b', cursor: 'pointer' }}>✕</button>
                  </div>
                  {historicoAtivo.length === 0 ? (
                    <p style={{ color: '#64748b', margin: 0, fontSize: '14px' }}>Nenhuma alteração registrada.</p>
                  ) : (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '8px' }}>
                      {historicoAtivo.map(h => (
                        <div key={h.id} style={{ padding: '10px 12px', backgroundColor: '#0f1115', borderRadius: '6px', fontSize: '13px' }}>
                          <span style={{ color: '#94a3b8' }}>{new Date(h.data_alteracao).toLocaleString('pt-BR')}</span>
                          {' — '}
                          <strong style={{ color: '#e2e8f0' }}>{LABEL_CAMPO[h.campo] || h.campo}</strong>
                          {': '}
                          <span style={{ color: '#ef4444' }}>{h.valor_anterior || '—'}</span>
                          {' → '}
                          <span style={{ color: '#10b981' }}>{h.valor_novo || '—'}</span>
                        </div>
                      ))}
                    </div>
                  )}
                </div>
              )}

              {loadingAtivos ? <p style={{ color: '#64748b' }}>Carregando...</p> : ativosFiltrados.length === 0 ? (
                <p style={{ color: '#64748b' }}>Nenhuma máquina encontrada.</p>
              ) : (
                <div style={{ overflowX: 'auto', borderRadius: '12px', border: '1px solid #1f232b' }}>
                  <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', backgroundColor: '#13151a' }}>
                    <thead>
                      <tr style={{ backgroundColor: '#0f1115', borderBottom: '2px solid #1f232b' }}>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Patrimônio</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Tipo</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Equipamento</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Dono</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Setor</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Hardware</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Status</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Ações</th>
                      </tr>
                    </thead>
                    <tbody>
                      {ativosFiltrados.map(a => (
                        <tr key={a.id} style={{ borderBottom: '1px solid #1f232b' }}>
                          <td style={{ padding: '14px 16px', fontWeight: 'bold', color: '#38bdf8' }}>{a.patrimonio}</td>
                          <td style={{ padding: '14px 16px', fontSize: '12px', color: '#94a3b8' }}>{TIPOS_EQUIPAMENTO.find(t => t.value === a.tipo)?.label || a.tipo || '—'}</td>
                          <td style={{ padding: '14px 16px', color: '#e2e8f0' }}>
                            {a.equipamento}
                            {garantiaExpirada(a.data_garantia) && (
                              <span style={{ marginLeft: '6px', padding: '2px 6px', borderRadius: '4px', fontSize: '10px', fontWeight: 'bold', backgroundColor: '#7f1d1d', color: '#fca5a5' }}>GARANTIA</span>
                            )}
                          </td>
                          <td style={{ padding: '14px 16px', color: '#e2e8f0' }}>{a.usuario_responsavel || a.responsavel}</td>
                          <td style={{ padding: '14px 16px', color: '#94a3b8' }}>{a.setor}</td>
                          <td style={{ padding: '14px 16px', fontSize: '13px', color: '#64748b' }}>{a.processador || '—'} / {a.memoria_ram || '—'}{a.placa_grafica ? ` / ${a.placa_grafica}` : ''}</td>
                          <td style={{ padding: '14px 16px' }}>
                            <span style={{ padding: '4px 8px', borderRadius: '6px', fontSize: '11px', fontWeight: 'bold', backgroundColor: '#0c4a6e', color: '#38bdf8' }}>{a.status}</span>
                          </td>
                          <td style={{ padding: '14px 16px' }}>
                            <button onClick={() => verHistoricoAtivo(a)} style={{ padding: '4px 10px', marginRight: '6px', backgroundColor: '#6366f1', border: 'none', borderRadius: '4px', color: '#fff', cursor: 'pointer', fontWeight: 'bold', fontSize: '12px' }}>Hist</button>
                            <button onClick={() => iniciarEdicaoAtivo(a)} style={{ padding: '4px 10px', marginRight: '6px', backgroundColor: '#f59e0b', border: 'none', borderRadius: '4px', color: '#000', cursor: 'pointer', fontWeight: 'bold', fontSize: '12px' }}>Editar</button>
                            <button onClick={() => deletarAtivo(a.id)} style={{ padding: '4px 10px', backgroundColor: '#ef4444', border: 'none', borderRadius: '4px', color: '#fff', cursor: 'pointer', fontSize: '12px' }}>Excluir</button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          )}

          {/* ABA 2: ESTOQUE */}
          {abaAtiva === 'estoque' && (
            <div>
              <form onSubmit={handleEstoqueSubmit} style={{ backgroundColor: '#13151a', padding: '25px', borderRadius: '12px', border: '1px solid #1f232b', marginBottom: '35px' }}>
                <h3 style={{ color: '#38bdf8', marginTop: 0, marginBottom: '20px', fontSize: '20px', fontWeight: '600' }}>{editandoEstoque ? "🔄 Ajustar Saldo de Estoque" : "Adicionar Item ao Estoque"}</h3>
                <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '20px' }}>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Nome do Insumo / Item:</label>
                    <input type="text" value={estoqueForm.nome} onChange={e => setEstoqueForm({...estoqueForm, nome: e.target.value})} disabled={!!editandoEstoque} required style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', opacity: editandoEstoque ? 0.5 : 1, boxSizing: 'border-box' }} />
                  </div>
                  <div>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>{editandoEstoque ? "Nova Quantidade Geral:" : "Quantidade Inicial:"}</label>
                    <input type="number" value={estoqueForm.quantidade} onChange={e => setEstoqueForm({...estoqueForm, quantidade: parseInt(e.target.value) || 0})} required style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                  </div>
                </div>

                {!editandoEstoque && (
                  <div style={{ marginBottom: '20px' }}>
                    <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#94a3b8' }}>Descrição / Observações do Item:</label>
                    <textarea value={estoqueForm.descricao} onChange={e => setEstoqueForm({...estoqueForm, descricao: e.target.value})} rows={3} style={{ width: '100%', padding: '10px', backgroundColor: '#0f1115', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} placeholder="Ex: Marca X, lote Y..." />
                  </div>
                )}

                <button type="submit" style={{ padding: '12px 24px', backgroundColor: '#3b82f6', color: '#fff', border: 'none', borderRadius: '6px', cursor: 'pointer', fontWeight: '600', marginRight: '10px' }}>
                  {editandoEstoque ? "Confirmar Novo Saldo" : "Cadastrar no Estoque"}
                </button>
                {editandoEstoque && (
                  <button type="button" onClick={() => { setEditandoEstoque(null); setEstoqueForm({ nome: '', quantidade: 0, descricao: '' }); }} style={{ padding: '12px 24px', backgroundColor: '#475569', color: '#fff', border: 'none', borderRadius: '6px', cursor: 'pointer' }}>Cancelar</button>
                )}
              </form>

              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px', flexWrap: 'wrap', gap: '12px' }}>
                <div>
                  <h3 style={{ color: '#ffffff', fontSize: '20px', margin: 0, fontWeight: '600' }}>
                    Itens em Estoque {estoqueFiltrado.length !== estoque.length && `(${estoqueFiltrado.length}/${estoque.length})`}
                  </h3>
                  {alertasEstoque > 0 && (
                    <span style={{ fontSize: '12px', color: '#f59e0b', fontWeight: '600' }}>
                      {alertasEstoque} item(ns) com estoque baixo
                    </span>
                  )}
                </div>
                <div style={{ display: 'flex', gap: '8px' }}>
                  <button onClick={carregarHistoricoEstoque} style={{ display: 'flex', alignItems: 'center', gap: '6px', padding: '8px 14px', backgroundColor: '#1e293b', color: '#94a3b8', border: '1px solid #334155', borderRadius: '6px', cursor: 'pointer', fontSize: '13px' }}>
                    <History size={14} /> Histórico
                  </button>
                  <button onClick={() => exportarCsv('estoque')} style={{ display: 'flex', alignItems: 'center', gap: '6px', padding: '8px 14px', backgroundColor: '#1e293b', color: '#38bdf8', border: '1px solid #334155', borderRadius: '6px', cursor: 'pointer', fontSize: '13px' }}>
                    <Download size={14} /> Exportar CSV
                  </button>
                </div>
              </div>

              <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: '12px', marginBottom: '20px' }}>
                <div style={{ position: 'relative' }}>
                  <Search size={16} color="#64748b" style={{ position: 'absolute', left: '10px', top: '50%', transform: 'translateY(-50%)' }} />
                  <input type="text" placeholder="Buscar item ou descrição..." value={buscaEstoque} onChange={e => setBuscaEstoque(e.target.value)} style={{ width: '100%', padding: '10px 10px 10px 36px', backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff', boxSizing: 'border-box' }} />
                </div>
                <select value={filtroAlertaEstoque} onChange={e => setFiltroAlertaEstoque(e.target.value)} style={{ padding: '10px', backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '6px', color: '#fff' }}>
                  <option value="">Todos os itens</option>
                  <option value="baixo">Estoque baixo</option>
                  <option value="ok">Estoque OK</option>
                </select>
              </div>

              {mostrarHistoricoEstoque && (
                <div style={{ backgroundColor: '#13151a', border: '1px solid #1f232b', borderRadius: '12px', padding: '20px', marginBottom: '20px' }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '12px' }}>
                    <h4 style={{ margin: 0, color: '#38bdf8', fontSize: '16px' }}>
                      <History size={16} style={{ display: 'inline', marginRight: '6px' }} />
                      Histórico de movimentações
                    </h4>
                    <button onClick={() => { setMostrarHistoricoEstoque(false); setHistoricoEstoque([]); }} style={{ background: 'none', border: 'none', color: '#64748b', cursor: 'pointer' }}>✕</button>
                  </div>
                  {historicoEstoque.length === 0 ? (
                    <p style={{ color: '#64748b', margin: 0, fontSize: '14px' }}>Nenhuma movimentação registrada.</p>
                  ) : (
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '8px', maxHeight: '240px', overflowY: 'auto' }}>
                      {historicoEstoque.map(h => {
                        const item = estoque.find(i => i.id === h.item_id);
                        return (
                          <div key={h.id} style={{ padding: '10px 12px', backgroundColor: '#0f1115', borderRadius: '6px', fontSize: '13px' }}>
                            <span style={{ color: '#94a3b8' }}>{new Date(h.data_movimentacao).toLocaleString('pt-BR')}</span>
                            {' — '}
                            <strong style={{ color: '#e2e8f0' }}>{item?.item ?? `Item #${h.item_id}`}</strong>
                            {' · '}
                            <span style={{ color: h.tipo === 'ENTRADA' ? '#10b981' : '#f59e0b' }}>{h.tipo}</span>
                            {' '}{h.quantidade_alterada} un
                            {h.justificativa && <span style={{ color: '#64748b' }}> — {h.justificativa}</span>}
                          </div>
                        );
                      })}
                    </div>
                  )}
                </div>
              )}

              {loadingEstoque ? <p style={{ color: '#64748b' }}>Carregando...</p> : estoqueFiltrado.length === 0 ? (
                <p style={{ color: '#64748b' }}>Nenhum item encontrado.</p>
              ) : (
                <div style={{ overflowX: 'auto', borderRadius: '12px', border: '1px solid #1f232b' }}>
                  <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', backgroundColor: '#13151a' }}>
                    <thead>
                      <tr style={{ backgroundColor: '#0f1115', borderBottom: '2px solid #1f232b' }}>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>ID</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Nome do Item</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Quantidade</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Descrição / Observações</th>
                        <th style={{ padding: '14px 16px', color: '#94a3b8', fontSize: '13px', fontWeight: '600' }}>Ações</th>
                      </tr>
                    </thead>
                    <tbody>
                      {estoqueFiltrado.map(item => (
                        <tr key={item.id} style={{ borderBottom: '1px solid #1f232b', backgroundColor: item.alerta_reposicao ? '#1a1208' : 'transparent' }}>
                          <td style={{ padding: '14px 16px', fontWeight: 'bold', color: '#64748b' }}>#{item.id}</td>
                          <td style={{ padding: '14px 16px', fontWeight: '500', color: '#e2e8f0' }}>
                            {item.item}
                            {item.alerta_reposicao && (
                              <span style={{ marginLeft: '8px', padding: '2px 6px', borderRadius: '4px', fontSize: '10px', fontWeight: 'bold', backgroundColor: '#78350f', color: '#fbbf24' }}>BAIXO</span>
                            )}
                          </td>
                          <td style={{ padding: '14px 16px', fontWeight: 'bold', color: item.alerta_reposicao ? '#f59e0b' : '#10b981' }}>
                            {item.quantidade} un
                            {item.estoque_minimo != null && (
                              <span style={{ fontSize: '11px', color: '#64748b', fontWeight: 'normal', marginLeft: '6px' }}>(mín: {item.estoque_minimo})</span>
                            )}
                          </td>
                          <td style={{ padding: '14px 16px', color: '#94a3b8' }}>{item.descricao || '—'}</td>
                          <td style={{ padding: '14px 16px' }}>
                            <button onClick={() => { setEditandoEstoque(item); setEstoqueForm({ nome: item.item, quantidade: item.quantidade, descricao: '' }); }} style={{ padding: '4px 10px', marginRight: '6px', backgroundColor: '#f59e0b', border: 'none', borderRadius: '4px', color: '#000', cursor: 'pointer', fontWeight: 'bold', fontSize: '12px' }}>Qtd</button>
                            <button onClick={() => deletarEstoque(item.id)} style={{ padding: '4px 10px', backgroundColor: '#ef4444', border: 'none', borderRadius: '4px', color: '#fff', cursor: 'pointer', fontSize: '12px' }}>Excluir</button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          )}

          {/* ABAS FUTURAS: PROVISÓRIAS EM BREVE */}
          {(abaAtiva === 'manutencao' || abaAtiva === 'compras') && (
            <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', padding: '60px', borderRadius: '12px', border: '2px dashed #1f232b', backgroundColor: '#13151a', textAlign: 'center' }}>
              <div style={{ width: '50px', height: '50px', borderRadius: '12px', backgroundColor: '#1e293b', display: 'grid', placeItems: 'center', color: '#3b82f6', marginBottom: '16px' }}>
                <Boxes size={24} />
              </div>
              <h4 style={{ margin: '0 0 8px 0', fontSize: '18px', fontWeight: '600', color: '#fff' }}>Módulo em Desenvolvimento</h4>
              <p style={{ margin: 0, fontSize: '14px', color: '#64748b', maxWidth: '360px' }}>
                A tela de {getTituloAba()} está mapeada na interface e será integrada ao banco de dados no próximo passo.
              </p>
            </div>
          )}

        </main>
      </div>
    </div>
  );
}
