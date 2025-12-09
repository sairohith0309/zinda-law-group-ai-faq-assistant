import { useEffect, useState } from 'react'
import axios from 'axios'
import './App.css'

function App() {
  const [question, setQuestion] = useState('')
  const [messages, setMessages] = useState([]) // { role: 'user'|'bot', text: string }
  const [faqs, setFaqs] = useState([])
  const [topFaqs, setTopFaqs] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    // Load FAQs on startup
    const fetchFaqs = async () => {
      try {
        const res = await axios.get('/api/faqs/')
        setFaqs(res.data)
      } catch (err) {
        console.error(err)
        setError('Failed to load FAQs.')
      }
    }

    fetchFaqs()
  }, [])

  const handleAsk = async () => {
    const trimmed = question.trim()
    if (!trimmed) return

    setError('')
    setLoading(true)

    const userMsg = { role: 'user', text: trimmed }

    try {
      const res = await axios.post('/api/ask/', { question: trimmed })
      const aiAnswer = res.data.answer
      const retrieved = res.data.faqs || []

      setMessages(prev => [
        ...prev,
        userMsg,
        { role: 'bot', text: aiAnswer },
      ])
      setTopFaqs(retrieved)
      setQuestion('')
    } catch (err) {
      console.error(err)
      setError('Something went wrong while generating the answer.')
      setMessages(prev => [...prev, userMsg])
    } finally {
      setLoading(false)
    }
  }

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      if (!loading) {
        handleAsk()
      }
    }
  }

  const handleClickFaq = (faq) => {
    setQuestion(faq.question)
  }

  return (
    <div className="app-root">
      <div className="app-container">
        <header className="app-header">
          <div className="app-title-block">
            <div className="app-title">
              Zinda Law Group – AI FAQ Assistant
            </div>
            <p className="app-subtitle">
              Ask natural language questions and let a retrieval-augmented Gen AI assistant
              respond using curated legal FAQs from the firm.
            </p>
          </div>
          <div className="badge">
            <span style={{ marginRight: 6 }}>FULLSTACK · GEN AI</span>
            <span className="badge-dot" />
          </div>
        </header>

        <main className="app-main">
          <section className="card">
            <div className="card-header">
              <div>
                <div className="card-title">Q&A Console</div>
                <div className="card-subtitle">
                  Conversations are generated using legal FAQs and a language model.
                </div>
              </div>
            </div>

            <div className="chat-window">
              {messages.length === 0 && (
                <div className="message">
                  <div className="message-bubble bot">
                    Try asking something like: “How long do I have to file a personal injury claim?” or
                    “Do I have to go to court for my case?”
                  </div>
                </div>
              )}
              {messages.map((msg, idx) => (
                <div key={idx} className="message">
                  <div className={`message-label ${msg.role === 'user' ? 'user' : 'bot'}`}>
                    {msg.role === 'user' ? 'You' : 'Zinda AI'}
                  </div>
                  <div className={`message-bubble ${msg.role === 'user' ? 'user' : 'bot'}`}>
                    {msg.text}
                  </div>
                </div>
              ))}
            </div>
          </section>

          <aside className="card">
            <div className="card-header">
              <div>
                <div className="card-title">Retrieved FAQs</div>
                <div className="card-subtitle">
                  Top matches used as context for the AI response.
                </div>
              </div>
            </div>

            <div className="faq-list">
              {topFaqs.length === 0 && (
                <div className="faq-item">
                  <div className="faq-category">Guide</div>
                  <div className="faq-question">
                    Ask a question to see which FAQs the model uses as context.
                  </div>
                </div>
              )}

              {topFaqs.map(faq => (
                <div key={faq.id} className="faq-item">
                  <div className="faq-category">{faq.category || 'General'}</div>
                  <div className="faq-question">{faq.question}</div>
                  <div className="faq-answer-preview">
                    {faq.answer.slice(0, 110)}{faq.answer.length > 110 ? '…' : ''}
                  </div>
                </div>
              ))}

              {faqs.length > 0 && (
                <>
                  <div className="card-subtitle" style={{ marginTop: 10, marginBottom: 4 }}>
                    All FAQs (click to autofill a question)
                  </div>
                  {faqs.map(faq => (
                    <div
                      key={`all-${faq.id}`}
                      className="faq-item"
                      onClick={() => handleClickFaq(faq)}
                    >
                      <div className="faq-category">{faq.category || 'General'}</div>
                      <div className="faq-question">{faq.question}</div>
                    </div>
                  ))}
                </>
              )}
            </div>
          </aside>
        </main>

        <footer className="app-footer">
          <div className="input-row">
            <input
              className="text-input"
              type="text"
              placeholder="Type your legal question here…"
              value={question}
              onChange={e => setQuestion(e.target.value)}
              onKeyDown={handleKeyDown}
            />
            <button
              className="primary-button"
              onClick={handleAsk}
              disabled={loading}
            >
              {loading ? 'Thinking…' : 'Ask AI'}
              <span aria-hidden>✨</span>
            </button>
          </div>
          <div className="helper-text">
            <div className="helper-pill">
              RAG · Django · React · OpenAI
            </div>
            <div className={`status-text ${error ? 'error' : 'ok'}`}>
              {error
                ? error
                : 'User queries and AI responses are logged in the backend for later review.'}
            </div>
          </div>
        </footer>
      </div>
    </div>
  )
}

export default App