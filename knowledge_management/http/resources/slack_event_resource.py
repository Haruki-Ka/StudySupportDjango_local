class SlackEventResource:
    def success(self, post_id):
        return {
            'status': 'success',
            'post_id': str(post_id)
        }
