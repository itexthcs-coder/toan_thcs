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

def bt_dang8_p2_b1_c6_ds6(self):
    # Dạng 8: Phân tích tính chất phân số đặc biệt a/a, 0/b, -a/-b, a/-a
    n = random.choice([3, 4, 5, 6, 7, 8, 9])
    m = random.choice([2, 5, 7, 11])
    a = random.choice([3, 5, 7, 9])
    b = random.choice([4, 8, 10])
    while math.gcd(a, b) != 1:
        b = 8

    noidungcauhoi = ('Xét tính đúng, sai của các khẳng định sau về những phân số đặc biệt (với tử số và mẫu số là số nguyên, mẫu khác $0$):')

    l1 = [
        ('\\True Mọi phân số có dạng $\\dfrac{n}{n}$ (với $n \\in \\mathbb{Z}, n \\neq 0$, chẳng hạn $\\dfrac{-%s}{-%s}$) đều bằng $1$' % (n, n),
         'Đúng. Chia cả tử và mẫu của $\\dfrac{n}{n}$ cho $n$ ($n \\neq 0$) ta được $\\dfrac{1}{1} = 1$.'),
        ('Phân số $\\dfrac{-%s}{-%s}$ có giá trị bằng $-1$ vì cả tử số và mẫu số đều âm' % (n, n),
         'Sai. Chia cả tử và mẫu của $\\dfrac{-%s}{-%s}$ cho $-%s$ ta được $\\dfrac{1}{1} = 1$, không phải $-1$.' % (n, n, n))
    ]
    l2 = [
        ('\\True Phân số $\\dfrac{%s}{-%s}$ bằng $-1$ và có thể rút gọn thành $\\dfrac{-1}{1}$' % (n, n),
         'Đúng. Chia cả tử và mẫu của $\\dfrac{%s}{-%s}$ cho $-%s$ ta được $\\dfrac{-1}{1} = -1$.' % (n, n, n)),
        ('Phân số $\\dfrac{%s}{-%s}$ không rút gọn được thành số nguyên' % (n, n),
         'Sai. Vì $%s$ chia hết cho $-%s$ nên $\\dfrac{%s}{-%s} = -1$.' % (n, n, n, n))
    ]
    l3 = [
        ('\\True Phân số $\\dfrac{-%s}{-%s}$ là phân số có giá trị dương vì bằng phân số $\\dfrac{%s}{%s}$' % (a, b, a, b),
         'Đúng. Nhân cả tử và mẫu của $\\dfrac{-%s}{-%s}$ với $-1$ ta được $\\dfrac{%s}{%s}$, cả tử và mẫu đều dương.' % (a, b, a, b)),
        ('Phân số $\\dfrac{-%s}{-%s}$ là phân số có giá trị âm vì có dấu trừ ở tử và mẫu' % (a, b),
         'Sai. Khi nhân cả tử và mẫu với $-1$, ta được $\\dfrac{%s}{%s}$, đây là phân số dương.' % (a, b))
    ]
    l4 = [
        ('\\True Phân số $\\dfrac{0}{-%s}$ bằng phân số $\\dfrac{0}{%s}$ và là phân số bằng $0$' % (m, m + 3),
         'Đúng. Kiểm tra tích chéo: $0 \\cdot %s = (-%s) \\cdot 0 = 0$, và cả hai phân số đều biểu thị phép chia $0$ cho số khác $0$ nên bằng $0$.' % (m + 3, m)),
        ('Phân số $\\dfrac{%s}{0}$ cũng có giá trị bằng $0$ giống như phân số $\\dfrac{0}{%s}$' % (m, m),
         'Sai. Cách viết $\\dfrac{%s}{0}$ có mẫu bằng $0$ nên không phải là phân số (không thể chia cho $0$).' % (m))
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
