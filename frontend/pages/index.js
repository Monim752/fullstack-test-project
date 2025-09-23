import {useState, useEffect} from 'react'
import axios from 'axios'
import Preview from '../components/Preview'
import {BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer} from 'recharts'

export default function Home() {
    const [content, setContent] = useState('')
    const [imageUrl, setImageUrl] = useState('https://via.placeholder.com/600x400')
    const [platforms, setPlatforms] = useState(['twitter'])
    const [scheduledTime, setScheduledTime] = useState('')
    const [posts, setPosts] = useState([])

    async function submit() {
        const payload = {
            content,
            image_url: imageUrl,
            platforms,
            scheduled_time: new Date(scheduledTime).toISOString()
        }
        await axios.post('http://127.0.0.1:8000/schedule_post/', payload)
        fetchPosts()
    }

    async function fetchPosts() {
        const res = await axios.get('http://127.0.0.1:8000/posts/')
        setPosts(res.data)
    }

    useEffect(() => {
        fetchPosts()
    }, [])

    const analytics = [
        {name: 'published', value: posts.filter(p => p.status === 'published').length},
        {name: 'scheduled', value: posts.filter(p => p.status === 'scheduled').length},
        {name: 'failed', value: posts.filter(p => p.status === 'failed').length}
    ]

    return (
        <div style={{padding: 20}}>
            <h1>AI Social Scheduler — Starter UI</h1>

            <div style={{display: 'flex', gap: 20}}>
                <div style={{flex: 1}}>
                    <h3>Create scheduled post</h3>
                    <textarea
                        value={content}
                        onChange={e => setContent(e.target.value)}
                        rows={6}
                        style={{width: '100%'}}
                    />
                    <input
                        value={imageUrl}
                        onChange={e => setImageUrl(e.target.value)}
                        style={{width: '100%'}}
                    />
                    <input
                        type="datetime-local"
                        onChange={e => setScheduledTime(e.target.value)}
                    />
                    <button onClick={submit}>Schedule</button>

                    <h3>Analytics</h3>
                    <div style={{width: 400, height: 200}}>
                        <ResponsiveContainer>
                            <BarChart data={analytics}>
                                <XAxis dataKey="name"/>
                                <YAxis/>
                                <Tooltip/>
                                <Bar dataKey="value"/>
                            </BarChart>
                        </ResponsiveContainer>
                    </div>
                </div>

                <div style={{width: 420}}>
                    <h3>Preview</h3>
                    <Preview imageUrl={imageUrl} overlayText={content}/>

                    <h3>Scheduled posts</h3>
                    <ul>
                        {posts.map(p => (
                            <li key={p.id}>
                                {new Date(p.scheduled_time).toLocaleString()} — {p.status} —{' '}
                                {typeof p.platforms === 'string'
                                    ? p.platforms
                                    : p.platforms.join(', ')}
                            </li>
                        ))}
                    </ul>
                </div>
            </div>
            <div style={{marginTop: '10px'}}>
                <button onClick={submit} style={{marginRight: '10px'}}>Schedule</button>
                <button
                    onClick={async () => {
                        const res = await axios.post(
                            'http://127.0.0.1:8000/ai/suggest/?content=' + encodeURIComponent(content)
                        )
                        alert(
                            "Hashtags: " +
                            res.data.hashtags.join(" ") +
                            "\\nBest Time: " +
                            new Date(res.data.best_time).toLocaleString()
                        )
                    }}
                >
                    Suggest Hashtags
                </button>
            </div>
        </div>
    )
}
