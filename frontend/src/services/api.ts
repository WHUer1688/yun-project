import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8080/api'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export interface Article {
  id?: number
  title: string
  content: string
  author?: string
  category?: string
  createdAt?: string
  updatedAt?: string
}

export interface ArticleListResponse {
  articles: Article[]
  currentPage: number
  totalItems: number
  totalPages: number
}

export const articleService = {
  // 获取文章列表
  getArticles: async (page: number = 0, size: number = 10): Promise<ArticleListResponse> => {
    const response = await apiClient.get<ArticleListResponse>('/articles', {
      params: { page, size },
    })
    return response.data
  },

  // 获取文章详情
  getArticle: async (id: number): Promise<Article> => {
    const response = await apiClient.get<Article>(`/articles/${id}`)
    return response.data
  },

  // 创建文章
  createArticle: async (article: Omit<Article, 'id'>): Promise<Article> => {
    const response = await apiClient.post<Article>('/articles', article)
    return response.data
  },

  // 更新文章
  updateArticle: async (id: number, article: Partial<Article>): Promise<Article> => {
    const response = await apiClient.put<Article>(`/articles/${id}`, article)
    return response.data
  },

  // 删除文章
  deleteArticle: async (id: number): Promise<void> => {
    await apiClient.delete(`/articles/${id}`)
  },
}



