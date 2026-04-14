# 도커파일의 상위경로에서 실행해야함
FROM nginx:1.29.7-alpine

# 1. 설정 파일 복사
COPY default.conf /etc/nginx/conf.d/default.conf

# 2. html 폴더 안의 모든 파일(index.html, company.html 등)을 통째로 복사
COPY html/ /usr/share/nginx/html/

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]