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

def bt_dang6_p2_b1_c6_ds6(self):
    # Dạng 6: Áp dụng tính chất cơ bản của phân số và đưa phân số về mẫu dương
    p = random.choice([-5, -3, -2, 2, 3, 5, 7])
    q = random.choice([4, 6, 8, 9])
    while math.gcd(abs(p), q) != 1:
        q = 11
    k_div = random.choice([3, 4, 5])
    a = -p * k_div if p > 0 else p * k_div
    b = -q * k_div  # mau luon am

    # Rut gon co mau duong:
    fr = Fraction(a, b)
    rp, rq = fr.numerator, fr.denominator
    m_mul = random.choice([-3, -2, 2, 3])

    noidungcauhoi = ('Cho phân số $P = \\dfrac{%s}{%s}$. Xét tính đúng, sai của các khẳng định sau:' % (a, b))

    l1 = [
        ('\\True Khi nhân cả tử và mẫu của $P$ với $-1$, ta được phân số có mẫu dương là $\\dfrac{%s}{%s}$' % (-a, -b),
         'Đúng. Nhân cả tử và mẫu với $-1$ không làm thay đổi giá trị phân số: $\\dfrac{%s}{%s} = \\dfrac{(%s)\\cdot(-1)}{(%s)\\cdot(-1)} = \\dfrac{%s}{%s}$.' % (a, b, a, b, -a, -b)),
        ('Khi nhân cả tử và mẫu của $P$ với $-1$, ta được phân số $\\dfrac{%s}{%s}$' % (a, -b),
         'Sai. Phải nhân \\textbf{cả tử số và mẫu số} với cùng một số $-1$, tức tử số cũng đổi dấu thành $%s$, được $\\dfrac{%s}{%s}$.' % (-a, -a, -b))
    ]
    l2 = [
        ('\\True Chia cả tử và mẫu của $P$ cho $-%s$ ta được phân số tối giản có mẫu dương là $\\dfrac{%s}{%s}$' % (k_div, rp, rq),
         'Đúng. Vì $-%s$ là ước chung của $%s$ và $%s$ nên $\\dfrac{%s}{%s} = \\dfrac{(%s) : (-%s)}{(%s) : (-%s)} = \\dfrac{%s}{%s}$.' % (k_div, a, b, a, b, a, k_div, b, k_div, rp, rq)),
        ('Chia cả tử và mẫu của $P$ cho $%s$ ta thu được ngay phân số tối giản $\\dfrac{%s}{%s}$' % (k_div, -rp, rq),
         'Sai. Chia cho $%s$ ta được $\\dfrac{%s}{%s}$ vẫn còn mẫu âm, không phải $\\dfrac{%s}{%s}$.' % (k_div, a // k_div, b // k_div, -rp, rq))
    ]
    l3 = [
        ('\\True Phân số $P$ bằng phân số $\\dfrac{%s}{%s}$' % (rp * m_mul, rq * m_mul),
         'Đúng. Vì $P = \\dfrac{%s}{%s} = \\dfrac{(%s) \\cdot (%s)}{%s \\cdot (%s)} = \\dfrac{%s}{%s}$.' % (rp, rq, rp, m_mul, rq, m_mul, rp * m_mul, rq * m_mul)),
        ('Phân số $P$ bằng phân số $\\dfrac{%s}{%s}$' % (rp + m_mul, rq + m_mul),
         'Sai. Tính chất cơ bản chỉ cho phép nhân (hoặc chia) cả tử và mẫu với cùng một số khác $0$, không được cộng cùng một số vào tử và mẫu.')
    ]
    l4 = [
        ('\\True Tổng của tử số và mẫu số khi viết $P$ thành phân số tối giản có mẫu dương bằng $%s$' % (rp + rq),
         'Đúng. Phân số tối giản có mẫu dương bằng $P$ là $\\dfrac{%s}{%s}$, có tổng tử và mẫu là $%s + %s = %s$.' % (rp, rq, rp, rq, rp + rq)),
        ('Mọi phân số bằng $P$ đều là phân số có tử số âm',
         'Sai. Nếu cả tử và mẫu âm thì phân số có giá trị dương (hoặc có thể chọn mẫu âm sao cho tử đổi dấu).') if rp > 0 else
        ('Mọi phân số bằng $P$ đều có tử số âm và mẫu số dương',
         'Sai. Chẳng hạn chính dạng ban đầu $P = \\dfrac{%s}{%s}$ có mẫu số âm (hoặc nhân cả tử và mẫu với số âm thì tử thành dương, mẫu thành âm).' % (a, b))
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
