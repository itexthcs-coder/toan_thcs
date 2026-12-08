import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang18_p2_b3_c5_ds7(self):
    # Dạng 18 (Thực tế Giao thông): Biến động vận tốc trung bình qua các khung giờ cao điểm
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        v8 = random.choice([12, 15])
        v6 = 3 * v8
        v7 = v8 + random.choice([10, 12])
        v9 = v8 + random.choice([18, 22])
        v10 = v6 - random.choice([3, 5])
        quang_duong = v8

        tabular = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Khung giờ & $6\\text{h}00$ & $7\\text{h}00$ & $8\\text{h}00$ & $9\\text{h}00$ & $10\\text{h}00$ \\\\ \\hline\n'
            'Vận tốc ($\\text{km/h}$) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
            % (v6, v7, v8, v9, v10)
        )

        noidungcauhoi = (
            'Một ứng dụng bản đồ thống kê vận tốc trung bình ($\\text{km/h}$) của dòng phương tiện trên một tuyến đường huyết mạch vào các khung giờ buổi sáng như bảng sau:\\* %s'
            % (tabular)
        )

        da1_d = '\\True Khung giờ cao điểm ùn tắc nhất trên tuyến đường này rơi vào khoảng $8\\text{h}00$ sáng'
        da1_s = 'Khung giờ cao điểm ùn tắc nhất trên tuyến đường này rơi vào khoảng $7\\text{h}00$ sáng'
        lg1 = 'Vận tốc trung bình thấp nhất là $%s\\text{ km/h}$ tại thời điểm $8\\text{h}00$ sáng, cho thấy đây là khung giờ ùn tắc nghiêm trọng nhất.' % (v8)

        da2_d = '\\True Từ $6\\text{h}00$ đến $7\\text{h}00$, vận tốc phương tiện giảm nhanh hơn so với khoảng từ $7\\text{h}00$ đến $8\\text{h}00$'
        da2_s = 'Từ $6\\text{h}00$ đến $7\\text{h}00$, vận tốc phương tiện giảm chậm hơn so với khoảng từ $7\\text{h}00$ đến $8\\text{h}00$'
        lg2 = 'Từ $6\\text{h}00$ đến $7\\text{h}00$, vận tốc giảm $%s - %s = %s\\text{ km/h}$. Từ $7\\text{h}00$ đến $8\\text{h}00$, vận tốc giảm $%s - %s = %s\\text{ km/h}$. Vì $%s > %s$ nên giai đoạn $6\\text{h}00$ đến $7\\text{h}00$ giảm nhanh hơn.' % (v6, v7, v6 - v7, v7, v8, v7 - v8, v6 - v7, v7 - v8)

        da3_d = '\\True Trên biểu đồ đoạn thẳng, đoạn nối từ $8\\text{h}00$ đến $9\\text{h}00$ đi lên rất dốc, phản ánh tình trạng giao thông giải tỏa nhanh sau giờ đi làm'
        da3_s = 'Trên biểu đồ đoạn thẳng, đoạn nối từ $8\\text{h}00$ đến $9\\text{h}00$ đi xuống rất dốc'
        lg3 = 'Từ $8\\text{h}00$ đến $9\\text{h}00$, vận tốc tăng vọt từ $%s\\text{ km/h}$ lên $%s\\text{ km/h}$ (tăng $%s\\text{ km/h}$), tạo thành đoạn thẳng đi lên rất dốc.' % (v8, v9, v9 - v8)

        da4_d = '\\True Nếu một người di chuyển quãng đường $%s\\text{ km}$ trên tuyến đường này, xuất phát lúc $8\\text{h}00$ sẽ mất thời gian gấp $3$ lần so với xuất phát lúc $6\\text{h}00$' % (quang_duong)
        da4_s = 'Nếu một người di chuyển quãng đường $%s\\text{ km}$ trên tuyến đường này, xuất phát lúc $8\\text{h}00$ sẽ mất thời gian gấp $2$ lần so với xuất phát lúc $6\\text{h}00$' % (quang_duong)
        lg4 = 'Thời gian di chuyển lúc $8\\text{h}00$ là $\\dfrac{%s}{%s} = 1$ giờ; lúc $6\\text{h}00$ là $\\dfrac{%s}{%s} = \\dfrac{1}{3}$ giờ. Vậy thời gian đi lúc $8\\text{h}00$ gấp $3$ lần lúc $6\\text{h}00$.' % (quang_duong, v8, quang_duong, v6)

        def count_true(ans):
            return sum('\\True' in x for x in ans)

        while True:
            c1 = random.choice([da1_d, da1_s])
            c2 = random.choice([da2_d, da2_s])
            c3 = random.choice([da3_d, da3_s])
            c4 = random.choice([da4_d, da4_s])
            if 1 <= count_true([c1, c2, c3, c4]) <= 3:
                break

        comb = list(zip([c1, c2, c3, c4], [lg1, lg2, lg3, lg4]))
        random.shuffle(comb)
        ans_s, sol_s = zip(*comb)

        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn\n'
            '{' + str(ans_s[0]) + '}\n'
            '{' + str(ans_s[1]) + '}\n'
            '{' + str(ans_s[2]) + '}\n'
            '{' + str(ans_s[3]) + '}\n'
            '\\loigiai{\n'
            '\\begin{enumEX}[a)]{1}\n'
            '\\item ' + str(sol_s[0]) + '\n'
            '\\item ' + str(sol_s[1]) + '\n'
            '\\item ' + str(sol_s[2]) + '\n'
            '\\item ' + str(sol_s[3]) + '\n'
            '\\end{enumEX}}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content
