import React, { useState, useEffect } from 'react';

interface Ativo {
  id: number;
  patrimonio: string;
  equipamento: string;
  usuario_responsavel?: string;
  responsavel?: string;
  setor: string;
  status: string;
  processador?: string;
  memoria_ram?: string;
  armazenamento?: string;
  observacoes?: string;
}

interface ItemEstoque {
  id: number;
  item: string;
  quantidade: number;
  descricao?: string;
}

export default function App() {
  const [abaAtiva, setAbaAtiva] = useState<'ativos' | 'estoque'>('ativos');
  
  const [ativos, setAtivos] = useState<Ativo[]>([]);
  const [loadingAtivos, setLoadingAtivos] = useState(true);
  const [editandoAtivo, setEditandoAtivo] = useState<Ativo | null>(null);
  const [ativoForm, setAtivoForm] = useState({
    equipamento: '', responsavel: '', setor: '', status: 'EM_USO',
    processador: '', memoria_ram: '', armazenamento: '', observacoes: ''
  });

  const [estoque, setEstoque] = useState<ItemEstoque[]>([]);
  const [loadingEstoque, setLoadingEstoque] = useState(true);
  const [editandoEstoque, setEditandoEstoque] = useState<ItemEstoque | null>(null);
  const [estoqueForm, setEstoqueForm] = useState({
    nome: '', quantidade: 0, descricao: ''
  });

  const carregarAtivos = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/ativos/');
      if (response.ok) setAtivos(await response.json());
    } catch (err) { console.error(err); }
    finally { setLoadingAtivos(false); }
  };

  const carregarEstoque = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/estoque/');
      if (response.ok) setEstoque(await response.json());
    } catch (err) { console.error(err); }
    finally { setLoadingEstoque(false); }
  };

  useEffect(() => {
    carregarAtivos();
    carregarEstoque();
  }, []);

  const handleAtivoSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const dadosParaEnviar = {
      equipamento: ativoForm.equipamento,
      usuario_responsavel: ativoForm.responsavel,
      setor: ativoForm.setor,
      status: ativoForm.status,
      processador: ativoForm.processador.trim() || null,
      memoria_ram: ativoForm.memoria_ram.trim() || null,
      armazenamento: ativoForm.armazenamento.trim() || null,
      observacoes: ativoForm.observacoes.trim() || null,
    };

    try {
      const url = editandoAtivo ? `http://localhost:8000/api/v1/ativos/${editandoAtivo.id}` : 'http://localhost:8000/api/v1/ativos/';
      const method = editandoAtivo ? 'PUT' : 'POST';
      
      const response = await fetch(url, {
        method: method,
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(dadosParaEnviar)
      });
      if (response.ok) {
        alert(editandoAtivo ? "Computador atualizado com sucesso!" : "Computador cadastrado com sucesso!");
        setAtivoForm({ equipamento: '', responsavel: '', setor: '', status: 'EM_USO', processador: '', memoria_ram: '', armazenamento: '', observacoes: '' });
        setEditandoAtivo(null);
        carregarAtivos();
      }
    } catch (err) { console.error(err); }
  };

  const deletarAtivo = async (id: number) => {
    if(!confirm("Tem certeza que deseja remover esta máquina?")) return;
    try {
      const response = await fetch(`http://localhost:8000/api/v1/ativos/${id}`, { method: 'DELETE' });
      if (response.ok) {
        alert("Máquina removida!");
        carregarAtivos();
      }
    } catch (err) { console.error(err); }
  };

  const iniciarEdicaoAtivo = (ativo: Ativo) => {
    setEditandoAtivo(ativo);
    setAtivoForm({
      equipamento: ativo.equipamento,
      responsavel: ativo.usuario_responsavel || ativo.responsavel || '',
      setor: ativo.setor,
      status: ativo.status,
      processador: ativo.processador || '',
      memoria_ram: ativo.memoria_ram || '',
      armazenamento: ativo.armazenamento || '',
      observacoes: ativo.observacoes || ''
    });
  };

  const handleEstoqueSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      if (editandoEstoque) {
        // Rota PATCH exposta pelo seu backend para atualizar quantidade
        const response = await fetch(`http://localhost:8000/api/v1/estoque/${editandoEstoque.id}/quantidade`, {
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
        }
      } else {
        const dadosEstoque = {
          item: estoqueForm.nome,
          quantidade: estoqueForm.quantidade,
          descricao: estoqueForm.descricao.trim() || null
        };
        const response = await fetch('http://localhost:8000/api/v1/estoque/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(dadosEstoque)
        });
        if (response.ok) {
          alert("Item adicionado ao estoque!");
          setEstoqueForm({ nome: '', quantidade: 0, descricao: '' });
          carregarEstoque();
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
      const response = await fetch(`http://localhost:8000/api/v1/estoque/${id}`, { method: 'DELETE' });
      if (response.ok) {
        alert("Insumo removido do estoque!");
        carregarEstoque();
      }
    } catch (err) { console.error(err); }
  };

  return (
    <div style={{ backgroundColor: '#121214', color: '#e1e1e6', minHeight: '100vh', padding: '30px', fontFamily: 'Arial, sans-serif' }}>
      <h1 style={{ color: '#ffffff', fontSize: '28px', marginBottom: '25px', fontWeight: 'bold', borderBottom: '2px solid #29292e', paddingBottom: '15px' }}>
        💻 Painel Integrado - SIGAT
      </h1>
      
      <div style={{ display: 'flex', gap: '10px', marginBottom: '30px', borderBottom: '1px solid #29292e', paddingBottom: '10px' }}>
        <button onClick={() => setAbaAtiva('ativos')} style={{ padding: '10px 20px', backgroundColor: abaAtiva === 'ativos' ? '#00875f' : '#202024', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer', fontWeight: 'bold' }}>
          🖥️ Inventário de Máquinas
        </button>
        <button onClick={() => setAbaAtiva('estoque')} style={{ padding: '10px 20px', backgroundColor: abaAtiva === 'estoque' ? '#00875f' : '#202024', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer', fontWeight: 'bold' }}>
          📦 Estoque de Consumíveis
        </button>
      </div>

      {abaAtiva === 'ativos' && (
        <div>
          <form onSubmit={handleAtivoSubmit} style={{ backgroundColor: '#202024', padding: '25px', borderRadius: '8px', border: '1px solid #29292e', marginBottom: '35px' }}>
            <h3 style={{ color: '#00b37e', marginTop: 0, marginBottom: '5px', fontSize: '20px' }}>{editandoAtivo ? "📝 Editar Máquina" : "Cadastrar Nova Máquina"}</h3>
            <p style={{ fontSize: '12px', color: '#8d8d99', marginBottom: '20px' }}>* O código de patrimônio será gerenciado pelo servidor.</p>
            
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '20px' }}>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Modelo do Equipamento:</label>
                <input type="text" value={ativoForm.equipamento} onChange={e => setAtivoForm({...ativoForm, equipamento: e.target.value})} required style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Usuário Atual (Dono):</label>
                <input type="text" value={ativoForm.responsavel} onChange={e => setAtivoForm({...ativoForm, responsavel: e.target.value})} required style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Setor:</label>
                <input type="text" value={ativoForm.setor} onChange={e => setAtivoForm({...ativoForm, setor: e.target.value})} required style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Status:</label>
                <select value={ativoForm.status} onChange={e => setAtivoForm({...ativoForm, status: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }}>
                  <option value="EM_USO">Em Uso</option>
                  <option value="DISPONIVEL">Disponível</option>
                  <option value="MANUTENCAO">Manutenção</option>
                </select>
              </div>
            </div>

            <h4 style={{ color: '#00b37e', fontSize: '16px', marginBottom: '15px', borderBottom: '1px solid #29292e', paddingBottom: '5px' }}>🔧 Especificações de Hardware</h4>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: '20px', marginBottom: '25px' }}>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Processador:</label>
                <input type="text" value={ativoForm.processador} onChange={e => setAtivoForm({...ativoForm, processador: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Memória RAM:</label>
                <input type="text" value={ativoForm.memoria_ram} onChange={e => setAtivoForm({...ativoForm, memoria_ram: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Armazenamento:</label>
                <input type="text" value={ativoForm.armazenamento} onChange={e => setAtivoForm({...ativoForm, armazenamento: e.target.value})} style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
              </div>
            </div>

            <div style={{ marginBottom: '20px' }}>
              <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Componentes Adicionais / Observações:</label>
              <textarea value={ativoForm.observacoes} onChange={e => setAtivoForm({...ativoForm, observacoes: e.target.value})} rows={3} style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
            </div>

            <button type="submit" style={{ padding: '12px 24px', backgroundColor: '#00b37e', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer', fontWeight: 'bold', marginRight: '10px' }}>
              {editandoAtivo ? "Salvar Alterações" : "Salvar Computador"}
            </button>
            {editandoAtivo && (
              <button type="button" onClick={() => { setEditandoAtivo(null); setAtivoForm({ equipamento: '', responsavel: '', setor: '', status: 'EM_USO', processador: '', memoria_ram: '', armazenamento: '', observacoes: '' }); }} style={{ padding: '12px 24px', backgroundColor: '#7a7a80', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>Cancelar</button>
            )}
          </form>

          <h3 style={{ color: '#ffffff', fontSize: '22px', marginBottom: '15px' }}>Inventário Cadastrado</h3>
          {loadingAtivos ? <p style={{ color: '#8d8d99' }}>Carregando...</p> : (
            <div style={{ overflowX: 'auto', borderRadius: '8px', border: '1px solid #29292e' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', backgroundColor: '#202024' }}>
                <thead>
                  <tr style={{ backgroundColor: '#121214', borderBottom: '2px solid #29292e' }}>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Patrimônio</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Equipamento</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Dono</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Setor</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Hardware</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Status</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Ações</th>
                  </tr>
                </thead>
                <tbody>
                  {ativos.map(a => (
                    <tr key={a.id} style={{ borderBottom: '1px solid #29292e' }}>
                      <td style={{ padding: '12px 16px', fontWeight: 'bold', color: '#00b37e' }}>{a.patrimonio}</td>
                      <td style={{ padding: '12px 16px' }}>{a.equipamento}</td>
                      <td style={{ padding: '12px 16px' }}>{a.usuario_responsavel || a.responsavel}</td>
                      <td style={{ padding: '12px 16px' }}>{a.setor}</td>
                      <td style={{ padding: '12px 16px', fontSize: '13px', color: '#8d8d99' }}>{a.processador || '—'} / {a.memoria_ram || '—'}</td>
                      <td style={{ padding: '12px 16px' }}>
                        <span style={{ padding: '4px 8px', borderRadius: '4px', fontSize: '12px', fontWeight: 'bold', backgroundColor: '#00291d', color: '#00b37e' }}>{a.status}</span>
                      </td>
                      <td style={{ padding: '12px 16px' }}>
                        <button onClick={() => iniciarEdicaoAtivo(a)} style={{ padding: '4px 8px', marginRight: '5px', backgroundColor: '#fba94c', border: 'none', borderRadius: '4px', color: '#000', cursor: 'pointer', fontWeight: 'bold' }}>Editar</button>
                        <button onClick={() => deletarAtivo(a.id)} style={{ padding: '4px 8px', backgroundColor: '#f75a68', border: 'none', borderRadius: '4px', color: '#fff', cursor: 'pointer' }}>Excluir</button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}

      {abaAtiva === 'estoque' && (
        <div>
          <form onSubmit={handleEstoqueSubmit} style={{ backgroundColor: '#202024', padding: '25px', borderRadius: '8px', border: '1px solid #29292e', marginBottom: '35px' }}>
            <h3 style={{ color: '#00b37e', marginTop: 0, marginBottom: '20px', fontSize: '20px' }}>{editandoEstoque ? "🔄 Ajustar Saldo de Estoque" : "Adicionar Item ao Estoque"}</h3>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '20px', marginBottom: '20px' }}>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Nome do Insumo / Item:</label>
                <input type="text" value={estoqueForm.nome} onChange={e => setEstoqueForm({...estoqueForm, nome: e.target.value})} disabled={!!editandoEstoque} required style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff', opacity: editandoEstoque ? 0.5 : 1 }} />
              </div>
              <div>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>{editandoEstoque ? "Nova Quantidade Geral:" : "Quantidade Inicial:"}</label>
                <input type="number" value={estoqueForm.quantidade} onChange={e => setEstoqueForm({...estoqueForm, quantidade: parseInt(e.target.value) || 0})} required style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} />
              </div>
            </div>
            
            {!editandoEstoque && (
              <div style={{ marginBottom: '20px' }}>
                <label style={{ display: 'block', fontSize: '14px', marginBottom: '8px', color: '#c4c4cc' }}>Descrição / Observações do Item:</label>
                <textarea value={estoqueForm.descricao} onChange={e => setEstoqueForm({...estoqueForm, descricao: e.target.value})} rows={3} style={{ width: '100%', padding: '10px', backgroundColor: '#121214', border: '1px solid #29292e', borderRadius: '4px', color: '#fff' }} placeholder="Ex: Marca X, lote Y..." />
              </div>
            )}

            <button type="submit" style={{ padding: '12px 24px', backgroundColor: '#00b37e', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer', fontWeight: 'bold', marginRight: '10px' }}>
              {editandoEstoque ? "Confirmar Novo Saldo" : "Cadastrar no Estoque"}
            </button>
            {editandoEstoque && (
              <button type="button" onClick={() => { setEditandoEstoque(null); setEstoqueForm({ nome: '', quantidade: 0, descricao: '' }); }} style={{ padding: '12px 24px', backgroundColor: '#7a7a80', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>Cancelar</button>
            )}
          </form>

          <h3 style={{ color: '#ffffff', fontSize: '22px', marginBottom: '15px' }}>Itens em Estoque</h3>
          {loadingEstoque ? <p style={{ color: '#8d8d99' }}>Carregando...</p> : (
            <div style={{ overflowX: 'auto', borderRadius: '8px', border: '1px solid #29292e' }}>
              <table style={{ width: '100%', borderCollapse: 'collapse', textAlign: 'left', backgroundColor: '#202024' }}>
                <thead>
                  <tr style={{ backgroundColor: '#121214', borderBottom: '2px solid #29292e' }}>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>ID</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Nome do Item</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Quantidade</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Descrição / Observações</th>
                    <th style={{ padding: '12px 16px', color: '#c4c4cc' }}>Ações</th>
                  </tr>
                </thead>
                <tbody>
                  {estoque.map(item => (
                    <tr key={item.id} style={{ borderBottom: '1px solid #29292e' }}>
                      <td style={{ padding: '12px 16px', fontWeight: 'bold', color: '#8d8d99' }}>#{item.id}</td>
                      <td style={{ padding: '12px 16px', fontWeight: '500' }}>{item.item}</td>
                      <td style={{ padding: '12px 16px', fontWeight: 'bold', color: '#00b37e' }}>{item.quantidade} un</td>
                      <td style={{ padding: '12px 16px', color: '#8d8d99' }}>{item.descricao || '—'}</td>
                      <td style={{ padding: '12px 16px' }}>
                        <button onClick={() => { setEditandoEstoque(item); setEstoqueForm({ nome: item.item, quantidade: item.quantidade, descricao: '' }); }} style={{ padding: '4px 8px', marginRight: '5px', backgroundColor: '#fba94c', border: 'none', borderRadius: '4px', color: '#000', cursor: 'pointer', fontWeight: 'bold' }}>Qtd</button>
                        <button onClick={() => deletarEstoque(item.id)} style={{ padding: '4px 8px', backgroundColor: '#f75a68', border: 'none', borderRadius: '4px', color: '#fff', cursor: 'pointer' }}>Excluir</button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
