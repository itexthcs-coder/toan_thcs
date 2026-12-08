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

def bt_dang1_p2_b3_c5_ds7(self):
    # Dạng 1: Đọc, phân tích tính chất đoạn thẳng, độ dốc và giá trị trung bình của dãy số liệu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            y1 = random.randint(8, 16)
            d1 = random.randint(3, 7)
            y2 = y1 + d1
            y3 = y2
            d2 = d1 + random.randint(2, 5)
            y4 = y3 + d2
            y5 = random.randint(10, y2)
            tong = y1 + y2 + y3 + y4 + y5
            if tong % 5 == 0:
                tb = tong // 5
                break
        ymax = max(y1, y2, y3, y4, y5)
        y_top = ((ymax // 5) + 1) * 5
        step = 5
        h1 = round(y1 / step * 0.7, 2)
        h2 = round(y2 / step * 0.7, 2)
        h3 = round(y3 / step * 0.7, 2)
        h4 = round(y4 / step * 0.7, 2)
        h5 = round(y5 / step * 0.7, 2)
        hmax = round(y_top / step * 0.7, 2)

        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\draw[->, line width=1pt] (0,0) -- (6.2,0) node[below] {$t$};\n'
            '\\draw[->, line width=1pt] (0,0) -- (0,%s) node[left] {$y$};\n'
            '\\node[below left] at (0,0) {$0$};\n'
            '\\foreach \\x in {1,2,3,4,5} { \\draw[line width=1pt] (\\x,0.08)--(\\x,-0.08) node[below] {$\\x$}; }\n'
            '\\foreach \\v/\\p in {%s} { \\draw[line width=1pt] (0.08,\\p)--(-0.08,\\p) node[left] {$\\v$}; \\draw[dashed, gray!50] (0,\\p)--(5.5,\\p); }\n'
            '\\coordinate (P1) at (1,%s);\\coordinate (P2) at (2,%s);\\coordinate (P3) at (3,%s);\\coordinate (P4) at (4,%s);\\coordinate (P5) at (5,%s);\n'
            '\\draw[line width=1pt] (P1)--(P2)--(P3)--(P4)--(P5);\n'
            '\\fill (P1) circle (1pt) node[above] {$%s$};\n'
            '\\fill (P2) circle (1pt) node[above] {$%s$};\n'
            '\\fill (P3) circle (1pt) node[above] {$%s$};\n'
            '\\fill (P4) circle (1pt) node[above] {$%s$};\n'
            '\\fill (P5) circle (1pt) node[below right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (hmax + 0.5, ','.join('%s/%s' % (v, round(v / step * 0.7, 2)) for v in range(step, y_top + 1, step)),
               h1, h2, h3, h4, h5, y1, y2, y3, y4, y5)
        )

        noidungcauhoi = (
            'Cho dãy số liệu biểu diễn giá trị của đại lượng $y$ theo biến thời gian $t$ (tính bằng phút) được minh họa bởi biểu đồ đoạn thẳng sau:\\* %s'
            % (tikz)
        )

        da1_d = '\\True Trên đoạn từ $t = 2$ đến $t = 3$, đoạn thẳng nối hai điểm dữ liệu nằm ngang (song song với trục hoành)'
        da1_s = 'Trên đoạn từ $t = 2$ đến $t = 3$, đoạn thẳng nối hai điểm dữ liệu có xu hướng đi lên'
        lg1 = 'Tại $t = 2$ và $t = 3$, đại lượng $y$ cùng nhận giá trị bằng $%s$ nên đoạn thẳng nối hai điểm này nằm ngang (song song với trục hoành).' % (y2)

        da2_d = '\\True Tốc độ tăng của $y$ trong khoảng từ $t = 1$ đến $t = 2$ nhỏ hơn tốc độ tăng từ $t = 3$ đến $t = 4$'
        da2_s = 'Tốc độ tăng của $y$ trong khoảng từ $t = 1$ đến $t = 2$ lớn hơn tốc độ tăng từ $t = 3$ đến $t = 4$'
        lg2 = 'Từ $t = 1$ đến $t = 2$, $y$ tăng $%s - %s = %s$ đơn vị. Từ $t = 3$ đến $t = 4$, $y$ tăng $%s - %s = %s$ đơn vị. Vì $%s < %s$ nên tốc độ tăng từ $t = 1$ đến $t = 2$ nhỏ hơn từ $t = 3$ đến $t = 4$.' % (y2, y1, d1, y4, y3, d2, d1, d2)

        da3_d = '\\True Giá trị trung bình của đại lượng $y$ qua $5$ mốc thời gian là $%s$' % (tb)
        da3_s = 'Giá trị trung bình của đại lượng $y$ qua $5$ mốc thời gian là $%s$' % (tb + 2)
        lg3 = 'Giá trị trung bình của $y$ qua $5$ mốc thời gian là $\\dfrac{%s + %s + %s + %s + %s}{5} = \\dfrac{%s}{5} = %s$.' % (y1, y2, y3, y4, y5, tong, tb)

        da4_d = '\\True Nếu vẽ trục đứng bắt đầu từ $0$ với mỗi đơn vị ứng với $1\\text{ cm}$ trên giấy vẽ, điểm cao nhất cách trục ngang $%s\\text{ cm}$' % (ymax)
        da4_s = 'Nếu vẽ trục đứng bắt đầu từ $0$ với mỗi đơn vị ứng với $1\\text{ cm}$ trên giấy vẽ, điểm cao nhất cách trục ngang $%s\\text{ cm}$' % (ymax + 5)
        lg4 = 'Giá trị lớn nhất của $y$ là $%s$ (đạt tại $t = 4$). Với tỉ lệ $1$ đơn vị ứng với $1\\text{ cm}$ và trục đứng bắt đầu từ $0$, điểm cao nhất cách trục ngang $%s\\text{ cm}$.' % (ymax, ymax)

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
