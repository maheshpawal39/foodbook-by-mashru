import { useState } from 'react'
import { DEFAULT_RECIPE_IMAGE } from '../utils/constants'
import { absoluteUrl } from '../services/api'

export default function ImageWithFallback({ src, alt = '', className = '', ...rest }) {
  const [failed, setFailed] = useState(false)
  const finalSrc = !src || failed ? DEFAULT_RECIPE_IMAGE : absoluteUrl(src)
  return (
    <img
      src={finalSrc}
      alt={alt}
      className={className}
      loading="lazy"
      onError={() => setFailed(true)}
      {...rest}
    />
  )
}
