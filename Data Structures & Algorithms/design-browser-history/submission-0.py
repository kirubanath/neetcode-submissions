class Site:
    def __init__(self, url, prev = None, next = None):
        self.url = url
        self.prev = prev
        self.next = next

class BrowserHistory:

    def __init__(self, homepage: str):
        self.homepage = Site(homepage)
        self.cur  = self.homepage

    def visit(self, url: str) -> None:

        new_site = Site(url)
        self.cur.next = new_site
        new_site.prev = self.cur
        self.cur = new_site        

    def back(self, steps: int) -> str:

        while self.cur.prev and steps:
            self.cur = self.cur.prev
            steps-=1

        return self.cur.url

        

    def forward(self, steps: int) -> str:

        while self.cur.next and steps:
            self.cur = self.cur.next
            steps-=1
        
        return self.cur.url
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)