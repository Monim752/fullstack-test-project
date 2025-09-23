export default function Preview({imageUrl, overlayText}) {
    return (
        <div style={{position: 'relative', width: 400, height: 300, border: '1px solid #ddd'}}>
            <img src={imageUrl} alt="preview" style={{width: '100%', height: '100%', objectFit: 'cover'}}/>
            <div style={{
                position: 'absolute',
                left: 10,
                right: 10,
                bottom: 20,
                textAlign: 'center',
                fontSize: 24,
                fontWeight: 700
            }}>
                {overlayText}
            </div>
        </div>
    )
}