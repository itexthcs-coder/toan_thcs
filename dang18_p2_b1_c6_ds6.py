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

def bt_dang18_p2_b1_c6_ds6(self):
    # Dạng 18: Bài toán thực tế pha chế nước đường theo tỉ lệ phân số bằng nhau
    p = random.choice([2, 3, 4])
    q = random.choice([5, 7, 9])
    while math.gcd(p, q) != 1:
        q = 7
    k1 = random.choice([10, 15, 20])
    k2 = random.choice([25, 30, 40])
    while k2 == k1:
        k2 = 30
    k3 = random.choice([12, 18])

    d1, n1 = p * k1, q * k1
    d2, n2 = p * k2, q * k2
    d3, n3 = p * k3 + 5, q * k3  # khong cung vi ngot!

    f_ngot = Fraction(d1, d1 + n1)

    noidungcauhoi = ('Để pha nước đường có độ ngọt chuẩn, bác đầu bếp pha theo các công thức sau: Cốc $A$ gồm $%s\\text{ g}$ đường và $%s\\text{ g}$ nước; Cốc $B$ gồm $%s\\text{ g}$ đường và $%s\\text{ g}$ nước; Cốc $C$ gồm $%s\\text{ g}$ đường và $%s\\text{ g}$ nước. Biết độ ngọt giống nhau nếu phân số biểu thị $\\dfrac{\\text{lượng đường}}{\\text{lượng nước}}$ bằng nhau. Xét tính đúng, sai của các khẳng định sau:' % (d1, n1, d2, n2, d3, n3))

    l1 = [
        ('\\True Tỉ số giữa lượng đường và lượng nước trong Cốc $A$ rút gọn đến tối giản bằng $\\dfrac{%s}{%s}$' % (p, q),
         'Đúng. Phân số $\\dfrac{%s}{%s}$ chia cả tử và mẫu cho $%s$ được phân số tối giản $\\dfrac{%s}{%s}$.' % (d1, n1, k1, p, q)),
        ('Tỉ số giữa lượng đường và lượng nước trong Cốc $A$ là phân số tối giản $\\dfrac{%s}{%s}$' % (d1, n1),
         'Sai. Cả $%s$ và $%s$ đều chia hết cho $%s > 1$ nên chưa tối giản.' % (d1, n1, k1))
    ]
    l2 = [
        ('\\True Cốc $A$ và Cốc $B$ có độ ngọt giống nhau vì $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$' % (d1, n1, d2, n2),
         'Đúng. Rút gọn $\\dfrac{%s}{%s}$ được $\\dfrac{%s}{%s}$, và rút gọn $\\dfrac{%s}{%s}$ cũng được $\\dfrac{%s}{%s}$ (hoặc kiểm tra $%s \\cdot %s = %s \\cdot %s = %s$).' % (d1, n1, p, q, d2, n2, p, q, d1, n2, n1, d2, d1 * n2)),
        ('Cốc $B$ ngọt hơn Cốc $A$ vì chứa lượng đường nhiều hơn',
         'Sai. Cả lượng đường và lượng nước của Cốc $B$ đều tăng cùng tỉ lệ so với Cốc $A$ nên $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$, độ ngọt hoàn toàn như nhau.' % (d1, n1, d2, n2))
    ]
    l3 = [
        ('\\True Cốc $C$ không có cùng độ ngọt với Cốc $A$ vì $%s \\cdot %s \\neq %s \\cdot %s$' % (d1, n3, n1, d3),
         'Đúng. Kiểm tra tích chéo: $%s \\cdot %s = %s \\neq %s \\cdot %s = %s$ nên $\\dfrac{%s}{%s} \\neq \\dfrac{%s}{%s}$.' % (d1, n3, d1 * n3, n1, d3, n1 * d3, d1, n1, d3, n3)),
        ('Cốc $C$ có cùng độ ngọt với Cốc $A$ vì giữ nguyên tỉ lệ chia hết',
         'Sai. Lượng đường ở Cốc $C$ bị tăng thêm $5\\text{ g}$ làm $\\dfrac{%s}{%s} \\neq \\dfrac{%s}{%s}$ nên Cốc $C$ ngọt hơn.' % (d3, n3, d1, n1))
    ]
    l4 = [
        ('\\True Trong Cốc $A$, lượng đường chiếm $\\dfrac{%s}{%s}$ tổng khối lượng nước đường' % (f_ngot.numerator, f_ngot.denominator),
         'Đúng. Tổng khối lượng nước đường trong Cốc $A$ là $%s + %s = %s\\text{ (g)}$. Vậy lượng đường chiếm $\\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ tổng khối lượng.' % (d1, n1, d1 + n1, d1, d1 + n1, f_ngot.numerator, f_ngot.denominator)),
        ('Nếu muốn pha một cốc cùng độ ngọt với Cốc $A$ mà dùng $%s\\text{ g}$ nước thì cần dùng $%s\\text{ g}$ đường' % (q * 10, p * 10 + 5),
         'Sai. Để giữ đúng phân số $\\dfrac{%s}{%s}$ với mẫu $%s$ ($= %s \\cdot 10$) thì lượng đường phải là $%s \\cdot 10 = %s\\text{ g}$.' % (p, q, q * 10, q, p, p * 10))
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
