import { Alert } from 'react-native';

const API_URL = 'http://192.168.1.64:5000'; 

export interface InventoryItem {
  id?: number;
  name: string;
  quantity: number;
  category: string;
  low_stock_threshold?: number;
  photo_url?: string;
  description?: string;
}

// --- 1. IA (Gemini) ---
export const classifyProduct = async (imageBase64: string): Promise<string> => {
  try {
    const formData = new FormData();
    formData.append('image', {
      uri: `data:image/jpeg;base64,${imageBase64}`,
      type: 'image/jpeg',
      name: 'upload.jpg',
    } as any);

    const response = await fetch(`${API_URL}/analyze-image`, {
      method: 'POST',
      body: formData,
    });
    return await response.json();
  } catch (error) {
    console.error("Erro IA:", error);
    return "Erro na análise.";
  }
};

// --- 2. OBTER ITENS (Compatível com o código antigo) ---
// Em vez de realtime, usamos "Polling" (pede ao servidor a cada 2 segundos)
export const getInventoryItems = (callback: (items: InventoryItem[]) => void) => {
  const fetchItems = () => {
    fetch(`${API_URL}/inventory`)
      .then(r => r.json())
      .then(data => {
        // O backend devolve { items: [...], ...stats }
        // Nós passamos apenas a lista de items para o callback
        if(data.items) callback(data.items);
        else callback([]); 
      })
      .catch(err => console.log("Erro fetch:", err));
  };

  fetchItems(); // Chama já
  const interval = setInterval(fetchItems, 2000); // Atualiza a cada 2s

  // Retorna função para parar de atualizar (unsubscribe)
  return () => clearInterval(interval);
};

// --- 3. ESTATÍSTICAS (Para a HomeScreen) ---
export const getInventoryStats = async () => {
  try {
    const response = await fetch(`${API_URL}/inventory`);
    const data = await response.json();
    return {
      totalItems: data.totalItems || 0,
      totalCategories: data.totalCategories || 0,
      lowStockItems: data.lowStockItems || 0,
      outOfStockItems: data.outOfStockItems || 0,
      recentlyAdded: data.items ? data.items.slice(0, 5) : [],
      categories: [],
      lowStockItemsList: [],
      outOfStockItemsList: []
    };
  } catch (error) {
    return { totalItems: 0, totalCategories: 0, lowStockItems: 0, outOfStockItems: 0, recentlyAdded: [] };
  }
};

// --- 4. ADICIONAR ---
export const addInventoryItem = async (item: any, photoBase64?: string) => {
  const formData = new FormData();
  formData.append('name', item.name);
  formData.append('category', item.category);
  formData.append('quantity', String(item.quantity));
  
  if (photoBase64) {
    formData.append('photo', {
      uri: `data:image/jpeg;base64,${photoBase64}`,
      type: 'image/jpeg',
      name: 'prod.jpg',
    } as any);
  }

  await fetch(`${API_URL}/inventory`, {
    method: 'POST',
    body: formData,
  });
};

// --- 5. EDITAR ---
export const updateInventoryItem = async (id: number, data: any) => {
  await fetch(`${API_URL}/inventory/${id}`, {
    method: 'PUT',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
  });
};

// --- 6. APAGAR ---
export const deleteInventoryItem = async (id: number) => {
  await fetch(`${API_URL}/inventory/${id}`, { method: 'DELETE' });
};

// --- 7. HISTÓRICO (Dummy para não crashar) ---
export const getItemHistory = async () => { return []; };
export const addToHistory = async () => { return; };