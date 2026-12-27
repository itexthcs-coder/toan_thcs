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

def bt_dang12_p2_b1_c6_ds6(self):
    # Dạng 12: Lập các cặp phân số bằng nhau từ một đẳng thức tích a.d = b.c
    p = random.choice([-5, -3, -2, 2, 3, 5])
    q = random.choice([4, 7, 11])
    while math.gcd(abs(p), q) != 1:
        q = 7
    k = random.choice([-3, -2, 2, 3])
    # a*d = b*c với a=p, b=q, c=p*k, d=q*k -> a*d = p*q*k, b*c = q*p*k
    a, b, c, d = p, q, p * k, q * k

    noidungcauhoi = ('Từ đẳng thức tích $(%s) \\cdot (%s) = (%s) \\cdot (%s)$, xét tính đúng, sai của các khẳng định sau về những cặp phân số bằng nhau lập được:' % (a, d, b, c))

    l1 = [
        ('\\True Lập được đẳng thức phân số $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (a, b, c, d),
         'Đúng. Từ $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ kiểm tra tích chéo ta có $(%s) \\cdot (%s) = (%s) \\cdot (%s)$, khớp với đẳng thức đã cho.' % (a, b, c, d, a, d, b, c)),
        ('Không lập được $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ vì $%s$ và $%s$ nằm khác vế' % (a, b, c, d, a, d),
         'Sai. Trong quy tắc bằng nhau, tử số vế trái ($%s$) nhân với mẫu số vế phải ($%s$) chính bằng $%s \\cdot (%s)$, nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ là đúng.' % (a, d, a, d, a, b, c, d))
    ]
    l2 = [
        ('\\True Lập được đẳng thức phân số $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (a, c, b, d),
         'Đúng. Từ $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$, nhân chéo cho $(%s) \\cdot (%s) = (%s) \\cdot (%s)$, đúng với giả thiết.' % (a, c, b, d, a, d, c, b)),
        ('Lập được đẳng thức phân số $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (a, d, b, c),
         'Sai. Kiểm tra tích chéo từ $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ cho $(%s) \\cdot (%s) \\neq (%s) \\cdot (%s)$.' % (a, d, b, c, a, c, d, b))
    ]
    l3 = [
        ('\\True Lập được đẳng thức phân số $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (d, b, c, a),
         'Đúng. Từ $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ nhân chéo ta được $(%s) \\cdot (%s) = (%s) \\cdot (%s)$, trùng với đẳng thức ban đầu.' % (d, b, c, a, d, a, b, c)),
        ('Lập được đẳng thức phân số $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (d, a, b, c),
         'Sai. Tích chéo của đẳng thức này là $(%s) \\cdot (%s) \\neq (%s) \\cdot (%s)$.' % (d, c, a, b))
    ]
    l4 = [
        ('\\True Từ đẳng thức tích bốn số nguyên khác $0$ đó, ta lập được đúng $4$ cặp phân số bằng nhau như: $\\dfrac{%s}{%s}=\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}=\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}=\\dfrac{%s}{%s}$; $\\dfrac{%s}{%s}=\\dfrac{%s}{%s}$' % (a, b, c, d, a, c, b, d, d, b, c, a, d, c, b, a),
         'Đúng. Hoán vị các số ở vị trí đường chéo trong quy tắc tích chéo luôn cho đúng $4$ đẳng thức hai phân số bằng nhau (khi đổi chỗ hai vế thì vẫn là cùng một cặp phân số).'),
        ('Từ đẳng thức tích đó chỉ lập được duy nhất $1$ cặp phân số bằng nhau',
         'Sai. Luôn lập được $4$ cặp đẳng thức phân số bằng nhau bằng cách hoán vị các thừa số cùng tích chéo.')
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True')) <= 3:
            break

    random.shuffle(ds)
    sa = [o for o, _ in ds]
    ss = [lg for _, lg in ds]

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(sa[0]) + '}\n'
               '{' + str(sa[1]) + '}\n'
               '{' + str(sa[2]) + '}\n'
               '{' + str(sa[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(ss[0]) + '\n'
               '\\item ' + str(ss[1]) + '\n'
               '\\item ' + str(ss[2]) + '\n'
               '\\item ' + str(ss[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
