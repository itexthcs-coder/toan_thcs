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

def bt_dang2_p2_b1_c6_ds6(self):
    # Dạng 2: Phân tích phân số biểu thị hai hình chữ nhật chia phần bằng nhau (TikZ)
    # Fix 2 hinh: H1 = 1x5 (to 2 o -> 2/5), H2 = 2x5 (to 4 o -> 4/10) hoac 1x4 (3/4) va 2x4 (6/8)
    cfg = random.choice([
        {'c': 5, 's': 2, 'r': 2, 'u': 3, 'v': 6},
        {'c': 4, 's': 3, 'r': 2, 'u': 1, 'v': 2},
        {'c': 5, 's': 3, 'r': 2, 'u': 2, 'v': 4}
    ])
    c = cfg['c']
    s = cfg['s']
    s2 = 2 * s
    c2 = 2 * c
    u = cfg['u']
    v = cfg['v']

    sh1 = '\n'.join(['\\fill[black!25] (%s,0) rectangle (%s,1.4);' % (i, i + 1) for i in range(s)])
    sh2 = '\n'.join(['\\fill[black!25] (%s,0.7) rectangle (%s,1.4); \\fill[black!25] (%s,0) rectangle (%s,0.7);' % (i, i + 1, i, i + 1) for i in range(s)])

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.68, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\begin{scope}[shift={(0,0)}]\n'
        '%s\n'
        '\\draw[line width=1pt] (0,0) rectangle (%s,1.4);\n'
        '\\foreach \\i in {1,...,%s}{\\draw[line width=0.8pt] (\\i,0)--(\\i,1.4);}\n'
        '\\node at (%s,-0.45) {Hình $(1)$};\n'
        '\\end{scope}\n'
        '\\begin{scope}[shift={(%s,0)}]\n'
        '%s\n'
        '\\draw[line width=1pt] (0,0) rectangle (%s,1.4);\n'
        '\\foreach \\i in {1,...,%s}{\\draw[line width=0.8pt] (\\i,0)--(\\i,1.4);}\n'
        '\\draw[line width=0.8pt] (0,0.7)--(%s,0.7);\n'
        '\\node at (%s,-0.45) {Hình $(2)$};\n'
        '\\end{scope}\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (sh1, c, c - 1, c / 2.0, c + 1.5, sh2, c, c - 1, c, c / 2.0)
    )

    noidungcauhoi = ('Cho hai hình chữ nhật có cùng kích thước được chia thành các phần bằng nhau và tô màu như Hình $(1)$ và Hình $(2)$ dưới đây. Xét tính đúng, sai của các khẳng định sau:\n%s' % (tikz))

    l1 = [
        ('\\True Phân số biểu thị phần tô màu của Hình $(1)$ là $\\dfrac{%s}{%s}$, của Hình $(2)$ là $\\dfrac{%s}{%s}$' % (s, c, s2, c2),
         'Đúng. Hình $(1)$ chia làm $%s$ phần bằng nhau và tô màu $%s$ phần nên biểu thị phân số $\\dfrac{%s}{%s}$. Hình $(2)$ chia làm $%s$ phần bằng nhau và tô màu $%s$ phần nên biểu thị phân số $\\dfrac{%s}{%s}$.' % (c, s, s, c, c2, s2, s2, c2)),
        ('Phân số biểu thị phần tô màu của Hình $(2)$ là $\\dfrac{%s}{%s}$' % (s, c2),
         'Sai. Hình $(2)$ có $%s$ ô tô màu trên tổng số $%s$ ô bằng nhau nên phải là phân số $\\dfrac{%s}{%s}$.' % (s2, c2, s2, c2))
    ]
    l2 = [
        ('\\True Hai phân số biểu thị phần tô màu ở hai hình bằng nhau vì phần diện tích tô màu ở hai hình bằng nhau',
         'Đúng. Hai hình chữ nhật có cùng kích thước và phần tô màu chiếm phần diện tích như nhau nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (kiểm tra tích chéo: $%s \\cdot %s = %s \\cdot %s = %s$).' % (s, c, s2, c2, s, c2, c, s2, s * c2)),
        ('Phân số ở Hình $(2)$ lớn hơn phân số ở Hình $(1)$ vì có nhiều ô tô màu hơn',
         'Sai. Tuy Hình $(2)$ có nhiều ô tô màu hơn nhưng mỗi ô ở Hình $(2)$ chỉ lớn bằng một nửa ô ở Hình $(1)$, nên tổng phần tô màu ở hai hình bằng nhau.')
    ]
    l3 = [
        ('\\True Phân số biểu thị phần không tô màu của Hình $(1)$ và Hình $(2)$ cũng bằng nhau vì $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (u, c, v, c2),
         'Đúng. Phần không tô màu của Hình $(1)$ là $\\dfrac{%s}{%s}$ và của Hình $(2)$ là $\\dfrac{%s}{%s}$; ta có $%s \\cdot %s = %s \\cdot %s = %s$ nên hai phân số bằng nhau.' % (u, c, v, c2, u, c2, c, v, u * c2)),
        ('Phân số biểu thị phần không tô màu của Hình $(1)$ và Hình $(2)$ không bằng nhau',
         'Sai. Phần không tô màu của Hình $(1)$ là $\\dfrac{%s}{%s}$ và của Hình $(2)$ là $\\dfrac{%s}{%s}$, hai phân số này bằng nhau.' % (u, c, v, c2))
    ]
    l4 = [
        ('\\True Nếu nhân cả tử và mẫu của phân số $\\dfrac{%s}{%s}$ với $2$, ta thu được đúng phân số $\\dfrac{%s}{%s}$' % (s, c, s2, c2),
         'Đúng. Theo tính chất cơ bản của phân số: $\\dfrac{%s}{%s} = \\dfrac{%s \\cdot 2}{%s \\cdot 2} = \\dfrac{%s}{%s}$.' % (s, c, s, c, s2, c2)),
        ('Phân số $\\dfrac{%s}{%s}$ là một phân số tối giản' % (s2, c2),
         'Sai. Cả tử và mẫu của phân số $\\dfrac{%s}{%s}$ đều chia hết cho $2$ nên chưa phải phân số tối giản.' % (s2, c2))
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
