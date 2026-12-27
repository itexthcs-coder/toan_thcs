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

def bt_dang12_p2_b2_c6_ds6(self):
    # Dạng 12: Biểu diễn phân số và hỗn số dương từ mô hình hình chữ nhật chia phần (TikZ)
    # 2 hinh nguyen (moi hinh chia 4 phan) + 1 hinh to 3/4 -> 2 3/4 = 11/4;
    # hoac 3 hinh nguyen (chia 5 phan) + 2/5 -> 3 2/5 = 17/5;
    # hoac 2 hinh nguyen (chia 3 phan) + 2/3 -> 2 2/3 = 8/3
    cfg = random.choice([
        {'q': 2, 'b': 4, 'r': 3},
        {'q': 3, 'b': 5, 'r': 2},
        {'q': 2, 'b': 3, 'r': 2},
        {'q': 3, 'b': 4, 'r': 1}
    ])
    q, b, r = cfg['q'], cfg['b'], cfg['r']
    a = q * b + r
    unshaded_r = b - r

    rects_cmds = []
    for k in range(q + 1):
        ox = k * 2.2
        if k < q:
            rects_cmds.append('\\fill[black!25] (%s,0) rectangle (%s,1.0);' % (ox, ox + 1.8))
        else:
            w_part = 1.8 * r / b
            rects_cmds.append('\\fill[black!25] (%s,0) rectangle (%s,1.0);' % (ox, ox + w_part))
        rects_cmds.append('\\draw[line width=1pt] (%s,0) rectangle (%s,1.0);' % (ox, ox + 1.8))
        for j in range(1, b):
            xj = ox + 1.8 * j / b
            rects_cmds.append('\\draw[line width=0.7pt] (%s,0)--(%s,1.0);' % (xj, xj))

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '%s\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % ('\n'.join(rects_cmds))
    )

    noidungcauhoi = ('Quan sát $%s$ hình chữ nhật giống hệt nhau, mỗi hình được chia thành $%s$ phần bằng nhau và tô màu như hình vẽ dưới đây. Xét tính đúng, sai của các khẳng định về số biểu thị tổng phần tô màu (lấy $1$ hình chữ nhật nguyên làm đơn vị):\n%s' % (q + 1, b, tikz))

    l1 = [
        ('\\True Phần tô màu biểu thị hỗn số dương là $%s\\dfrac{%s}{%s}$' % (q, r, b),
         'Đúng. Có $%s$ hình chữ nhật được tô màu nguyên vẹn và hình cuối cùng tô màu $%s$ trong $%s$ phần, nên phần tô màu biểu thị hỗn số $%s\\dfrac{%s}{%s}$.' % (q, r, b, q, r, b)),
        ('Phần tô màu biểu thị hỗn số dương là $%s\\dfrac{%s}{%s}$' % (q + 1, r, b),
         'Sai. Chỉ có $%s$ hình tô kín hoàn toàn (hình thứ $%s$ chỉ tô $%s$ phần), nên phần nguyên là $%s$.' % (q, q + 1, r, q))
    ]
    l2 = [
        ('\\True Phân số biểu thị tổng phần tô màu (với $1$ hình chữ nhật là đơn vị) bằng $\\dfrac{%s}{%s}$' % (a, b),
         'Đúng. Tổng cộng có $%s \\cdot %s + %s = %s$ ô tô màu, mỗi ô bằng $\\dfrac{1}{%s}$ hình chữ nhật, nên phân số biểu thị là $\\dfrac{%s}{%s}$ (bằng $%s\\dfrac{%s}{%s}$).' % (q, b, r, a, b, a, b, q, r, b)),
        ('Phân số biểu thị tổng phần tô màu bằng $\\dfrac{%s}{%s}$' % (a, (q + 1) * b),
         'Sai. Nếu lấy $1$ hình chữ nhật làm đơn vị (gồm $%s$ ô) thì mẫu số là $%s$, nên phân số biểu thị là $\\dfrac{%s}{%s}$.' % (b, b, a, b))
    ]
    l3 = [
        ('\\True Nếu lấy \\textbf{cả %s hình chữ nhật} ghép lại làm $1$ tổng thể thì phần tô màu chiếm phân số là $\\dfrac{%s}{%s}$ của tổng thể' % (q + 1, a, (q + 1) * b),
         'Đúng. Toàn bộ $%s$ hình chữ nhật gồm $%s \\cdot %s = %s$ ô bằng nhau, trong đó tô $%s$ ô nên chiếm $\\dfrac{%s}{%s}$ của cả bộ hình.' % (q + 1, q + 1, b, (q + 1) * b, a, a, (q + 1) * b)),
        ('Phần không tô màu ở hình cuối cùng biểu thị phân số $\\dfrac{%s}{%s}$ của $1$ hình chữ nhật' % (r, b),
         'Sai. Phần không tô màu ở hình cuối cùng gồm $%s - %s = %s$ ô, nên biểu thị $\\dfrac{%s}{%s}$ của $1$ hình chữ nhật.' % (b, r, unshaded_r, unshaded_r, b))
    ]
    l4 = [
        ('\\True Để phần tô màu tăng lên thành $%s$ hình chữ nhật nguyên thì cần tô thêm đúng $%s$ ô nhỏ nữa (tương ứng $\\dfrac{%s}{%s}$ hình chữ nhật)' % (q + 1, unshaded_r, unshaded_r, b),
         'Đúng. Hình cuối còn $%s - %s = %s$ ô chưa tô, tức $\\dfrac{%s}{%s}$ hình chữ nhật; tô thêm $%s$ ô nữa sẽ đủ $%s$ hình chữ nhật nguyên.' % (b, r, unshaded_r, unshaded_r, b, unshaded_r, q + 1)),
        ('Số ô đã tô màu ít hơn một nửa tổng số ô của cả $%s$ hình chữ nhật' % (q + 1),
         'Sai. Tổng số ô tô màu là $%s$, lớn hơn một nửa tổng số ô ($%s > \\dfrac{%s}{2}$).' % (a, a, (q + 1) * b))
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
