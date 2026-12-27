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

def bt_dang4_p2_b1_c6_ds6(self):
    # Dạng 4: Kiểm tra các cặp phân số bằng nhau thông qua quy tắc tích chéo
    p = random.choice([-4, -3, -2, 2, 3, 4])
    q = random.choice([5, 7, 9])
    while math.gcd(abs(p), q) != 1:
        q = 7
    k1 = random.choice([2, 3])
    k2 = random.choice([-4, -5])
    a1, b1 = p * k1, q * k1
    a2, b2 = p * k2, q * k2
    prod_eq = a1 * b2

    c_tu = random.choice([-5, -3, 3, 5])
    c_mau = random.choice([4, 8])
    while math.gcd(abs(c_tu), c_mau) != 1:
        c_mau = 4
    km = random.choice([-3, 3])
    c2_tu, c2_mau = -c_tu * km, c_mau * km  # khac dau!

    noidungcauhoi = ('Xét tính đúng, sai của các khẳng định về hai phân số bằng nhau dưới đây:')

    l1 = [
        ('\\True Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ bằng nhau' % (a1, b1, a2, b2),
         'Đúng. Ta có $(%s) \\cdot (%s) = %s$ và $(%s) \\cdot (%s) = %s$. Vì hai tích chéo bằng nhau nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$.' % (a1, b2, prod_eq, b1, a2, prod_eq, a1, b1, a2, b2)),
        ('Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ không bằng nhau vì một mẫu dương và một mẫu âm' % (a1, b1, a2, b2),
         'Sai. Kiểm tra tích chéo ta có $(%s) \\cdot (%s) = %s$ và $(%s) \\cdot (%s) = %s$, bằng nhau nên hai phân số này bằng nhau.' % (a1, b2, prod_eq, b1, a2, prod_eq))
    ]
    l2 = [
        ('\\True Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ không bằng nhau' % (c_tu, c_mau, c2_tu, c2_mau),
         'Đúng. Ta có $(%s) \\cdot (%s) = %s$ còn $(%s) \\cdot (%s) = %s$. Vì hai tích chéo khác nhau ($%s \\neq %s$) nên hai phân số không bằng nhau.' % (c_tu, c2_mau, c_tu * c2_mau, c_mau, c2_tu, c_mau * c2_tu, c_tu * c2_mau, c_mau * c2_tu)),
        ('Hai phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ bằng nhau' % (c_tu, c_mau, c2_tu, c2_mau),
         'Sai. Vì $(%s) \\cdot (%s) = %s \\neq (%s) \\cdot (%s) = %s$ nên hai phân số không bằng nhau.' % (c_tu, c2_mau, c_tu * c2_mau, c_mau, c2_tu, c_mau * c2_tu))
    ]
    m3 = random.choice([2, 3, 4])
    p3, q3 = random.choice([-5, -3, 2, 5]), random.choice([3, 7])
    while abs(p3) == q3:
        q3 = 7
    l3 = [
        ('\\True Cặp phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ bằng nhau vì đều bằng phân số tối giản $\\dfrac{%s}{%s}$' % (p3, -q3, -p3 * m3, q3 * m3, -p3, q3),
         'Đúng. Nhân cả tử và mẫu của $\\dfrac{%s}{%s}$ với $-%s$ ta được $\\dfrac{%s}{%s}$ (cùng bằng $\\dfrac{%s}{%s}$).' % (p3, -q3, m3, -p3 * m3, q3 * m3, -p3, q3)),
        ('Cặp phân số $\\dfrac{%s}{%s}$ và $\\dfrac{%s}{%s}$ đối nhau nên có tích chéo bằng nhau' % (p3, -q3, -p3 * m3, q3 * m3),
         'Sai. Hai phân số này bằng nhau (cùng bằng $\\dfrac{%s}{%s}$), không phải hai phân số đối nhau.' % (-p3, q3))
    ]
    n4 = random.choice([3, 4, 5, 6])
    k4 = random.choice([2, 3, 4])
    l4 = [
        ('\\True Phân số $\\dfrac{0}{%s}$ luôn bằng phân số $\\dfrac{0}{%s}$ vì $0 \\cdot (%s) = %s \\cdot 0 = 0$' % (n4, -n4 * k4, -n4 * k4, n4),
         'Đúng. Theo quy tắc bằng nhau: $0 \\cdot (%s) = 0$ và $%s \\cdot 0 = 0$, đồng thời cả hai phân số đều có giá trị bằng $0$.' % (-n4 * k4, n4)),
        ('Phân số $\\dfrac{0}{%s}$ lớn hơn phân số $\\dfrac{0}{%s}$ vì mẫu số $%s > %s$' % (n4, -n4 * k4, n4, -n4 * k4),
         'Sai. Hai phân số $\\dfrac{0}{%s}$ và $\\dfrac{0}{%s}$ cùng có giá trị bằng $0$ nên chúng bằng nhau.' % (n4, -n4 * k4))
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
