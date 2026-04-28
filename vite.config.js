// AI辅助生成：DeepSeek-R1-0528, 2026-04-10
// Vite代理配置解决跨域 - 前端3000端口代理到后端5000端口

import { defineConfig } from 'vite'

export default defineConfig({
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:5000',
        changeOrigin: true
      }
    }
  }
})