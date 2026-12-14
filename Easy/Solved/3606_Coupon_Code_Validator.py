class Solution:
    def validateCoupons(self, code: list[str], businessLine: list[str], isActive: list[bool]) -> list[str]:
        n = len(code)
        electronicsList = []
        groceryList = []
        pharmacyList = []
        restaurantList = []

        for i in range(n):
            doable = True
            for char in code[i]:
                if not('a'<=char.lower()<='z') and not(char =='_') and not('0'<=char<='9'):
                    doable = False
            if isActive[i] and doable and code[i]:
                if businessLine[i] == 'electronics':
                    electronicsList.append(code[i])
                elif businessLine[i] == 'grocery':
                    groceryList.append(code[i])
                elif businessLine[i] == 'pharmacy':
                    pharmacyList.append(code[i])
                elif businessLine[i] == 'restaurant':
                    restaurantList.append(code[i])
        electronicsList.sort()
        groceryList.sort()
        pharmacyList.sort()
        restaurantList.sort()
        returnList = electronicsList + groceryList + pharmacyList + restaurantList
        return returnList


sol = Solution()
print(sol.validateCoupons(c,b,a))

