import api from './api';

// Services
export const serviceService = {
  async getAll() {
    const response = await api.get('/services');
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/services/${id}`);
    return response.data;
  },

  async create(data) {
    const response = await api.post('/services', data);
    return response.data;
  },

  async update(id, data) {
    const response = await api.put(`/services/${id}`, data);
    return response.data;
  },

  async delete(id) {
    const response = await api.delete(`/services/${id}`);
    return response.data;
  },
  // Aliases expected by hooks
  async getServices(skip, limit) {
    // Pagination not supported by API spec here; ignoring skip/limit
    return this.getAll();
  },
  async getService(id) {
    return this.getById(id);
  },
  async createService(data) {
    return this.create(data);
  },
  async updateService(id, data) {
    return this.update(id, data);
  },
  async deleteService(id) {
    return this.delete(id);
  },
};

// Employés
export const employeeService = {
  async getAll() {
    const response = await api.get('/employees');
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/employees/${id}`);
    return response.data;
  },

  async create(data) {
    const response = await api.post('/employees', data);
    return response.data;
  },

  async update(id, data) {
    const response = await api.put(`/employees/${id}`, data);
    return response.data;
  },

  async delete(id) {
    const response = await api.delete(`/employees/${id}`);
    return response.data;
  },
  // Aliases expected by hooks
  async getEmployees(skip, limit) {
    // Pagination not supported here; ignoring skip/limit
    return this.getAll();
  },
  async getEmployee(id) {
    return this.getById(id);
  },
  async createEmployee(data) {
    return this.create(data);
  },
  async updateEmployee(id, data) {
    return this.update(id, data);
  },
  async deleteEmployee(id) {
    return this.delete(id);
  },
};

// Comptes
export const accountService = {
  async getAll() {
    const response = await api.get('/accounts');
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/accounts/${id}`);
    return response.data;
  },

  async create(data) {
    const response = await api.post('/accounts', data);
    return response.data;
  },
  // Aliases expected by hooks
  async getAccounts(skip, limit) {
    // Pagination not supported here; ignoring skip/limit
    return this.getAll();
  },
  async getAccount(id) {
    return this.getById(id);
  },
  async createAccount(data) {
    return this.create(data);
  },
};

// Demandes
export const requestService = {
  async getAll() {
    const response = await api.get('/requests');
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/requests/${id}`);
    return response.data;
  },

  async create(data) {
    const response = await api.post('/requests', data);
    return response.data;
  },

  async update(id, data) {
    const response = await api.put(`/requests/${id}`, data);
    return response.data;
  },

  async delete(id) {
    const response = await api.delete(`/requests/${id}`);
    return response.data;
  },
  // Extended endpoints used by hooks
  async getRequests(skip, limit) {
    // Pagination not implemented; return all
    return this.getAll();
  },
  async getMyRequests() {
    const response = await api.get('/requests/me');
    return response.data;
  },
  async getPendingRequests() {
    const response = await api.get('/requests/pending');
    return response.data;
  },
  async getRequest(id) {
    return this.getById(id);
  },
  async createRequest(data) {
    return this.create(data);
  },
  async updateRequest(id, data) {
    return this.update(id, data);
  },
  async deleteRequest(id) {
    return this.delete(id);
  },
  async approveRequest(id, level) {
    const response = await api.post(`/requests/${id}/approve`, { level });
    return response.data;
  },
  async rejectRequest({ id, reason }) {
    const response = await api.post(`/requests/${id}/reject`, { reason });
    return response.data;
  },
};

// Délégations
export const delegationService = {
  async getAll() {
    const response = await api.get('/delegations');
    return response.data;
  },

  async create(data) {
    const response = await api.post('/delegations', data);
    return response.data;
  },
};

// Workflows
export const workflowService = {
  async getAll() {
    const response = await api.get('/workflows');
    return response.data;
  },

  async create(data) {
    const response = await api.post('/workflows', data);
    return response.data;
  },
};