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


def bt_dang19_p2_b3_c6_ds6(self):
    # Dạng 19: Bài toán vòi chảy vào và vòi xả bớt ra trong 1 giờ (TikZ)
    while True:
        b1, b2, b3 = random.sample([3, 4, 5, 6, 8, 10, 12], 3)
        if math.lcm(b1, b2, b3) > 40:
            continue
        f1 = Fraction(1, b1)
        f2 = Fraction(1, b2)
        f3 = Fraction(1, b3)
        f_in = f1 + f2
        f_net = f_in - f3
        f_empty = Fraction(1, 1) - f_net
        if f_net > Fraction(1, 4) and f_empty > 0 and f_in.denominator > 1 and f_net.denominator > 1 and f_empty.denominator > 1:
            break

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.82, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\fill[black!14] (0,0) rectangle (4.0,0.85);\n'
        '\\draw[line width=1.1pt] (0,2.2)--(0,0)--(4.0,0)--(4.0,2.2);\n'
        '\\draw[line width=0.8pt, dashed] (0,0.85)--(4.0,0.85);\n'
        '\\draw[line width=1pt] (0.2,2.7)--(0.8,2.7)--(0.8,2.35);\n'
        '\\node[above] at (0.5,2.72) {Vòi 1};\n'
        '\\draw[line width=1pt] (3.8,2.7)--(3.2,2.7)--(3.2,2.35);\n'
        '\\node[above] at (3.5,2.72) {Vòi 2};\n'
        '\\draw[line width=1pt] (4.0,0.3)--(4.6,0.3)--(4.6,0.0);\n'
        '\\node[right] at (4.65,0.25) {Vòi xả};\n'
        '\\node at (2.0,0.42) {Nước trong bể};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = ('Một bể không có nước có hai vòi nước chảy vào và một vòi xả đáy. Trong $1$ giờ, Vòi $1$ chảy đầy $\\dfrac{1}{%s}$ bể, Vòi $2$ chảy đầy $\\dfrac{1}{%s}$ bể, còn Vòi xả rút bớt $\\dfrac{1}{%s}$ bể (như hình vẽ).\n%s\nKhi mở đồng thời cả ba vòi trong $1$ giờ, xét tính đúng, sai của các khẳng định sau:' % (b1, b2, b3, tikz))

    l1 = [
        ('\\True Tổng lượng nước do Vòi $1$ và Vòi $2$ cùng chảy vào trong $1$ giờ chiếm $\\dfrac{%s}{%s}$ bể' % (f_in.numerator, f_in.denominator),
         'Đúng. $\\dfrac{1}{%s} + \\dfrac{1}{%s} = \\dfrac{%s}{%s}$ (bể).' % (b1, b2, f_in.numerator, f_in.denominator)),
        ('Tổng lượng nước Vòi $1$ và Vòi $2$ chảy vào trong $1$ giờ là $\\dfrac{2}{%s}$ bể' % (b1 + b2),
         'Sai. Không cộng hai mẫu số; kết quả đúng là $\\dfrac{%s}{%s}$ bể.' % (f_in.numerator, f_in.denominator))
    ]
    l2 = [
        ('\\True Lượng nước thực tế còn lại trong bể sau $1$ giờ mở cả ba vòi là $\\dfrac{%s}{%s}$ bể' % (f_net.numerator, f_net.denominator),
         'Đúng. $\\dfrac{1}{%s} + \\dfrac{1}{%s} - \\dfrac{1}{%s} = \\dfrac{%s}{%s}$ (bể).' % (b1, b2, b3, f_net.numerator, f_net.denominator)),
        ('Lượng nước thực tế có trong bể sau $1$ giờ là $\\dfrac{%s}{%s}$ bể' % ((f_in + f3).numerator, (f_in + f3).denominator),
         'Sai. Vòi xả làm giảm bớt nước nên phải trừ đi $\\dfrac{1}{%s}$, được $\\dfrac{%s}{%s}$ bể.' % (b3, f_net.numerator, f_net.denominator))
    ]
    l3 = [
        ('\\True Sau $1$ giờ mở cả ba vòi, phần bể còn trống chiếm $\\dfrac{%s}{%s}$ bể' % (f_empty.numerator, f_empty.denominator),
         'Đúng. $1 - \\dfrac{%s}{%s} = \\dfrac{%s}{%s}$ (bể).' % (f_net.numerator, f_net.denominator, f_empty.numerator, f_empty.denominator)),
        ('Sau $1$ giờ mở cả ba vòi thì bể đã đầy nước',
         'Sai. Bể mới chứa $\\dfrac{%s}{%s} < 1$ bể, còn trống $\\dfrac{%s}{%s}$ bể.' % (f_net.numerator, f_net.denominator, f_empty.numerator, f_empty.denominator))
    ]
    l4 = [
        ('\\True Nếu đóng Vòi xả (chỉ mở Vòi $1$ và Vòi $2$) trong $1$ giờ thì lượng nước tăng thêm so với khi mở cả ba vòi đúng bằng $\\dfrac{1}{%s}$ bể' % (b3),
         'Đúng. Vì khi không xả, bể nhận thêm đúng phần nước bị xả là $\\dfrac{1}{%s}$ bể.' % (b3)),
        ('Khi mở cả ba vòi, mực nước trong bể bị rút cạn dần đi',
         'Sai. Vì lượng chảy vào trừ lượng xả ra bằng $\\dfrac{%s}{%s} > 0$, nên nước trong bể tăng thêm.' % (f_net.numerator, f_net.denominator))
    ]

    while True:
        ds = [random.choice(l1), random.choice(l2), random.choice(l3), random.choice(l4)]
        if 1 <= sum(1 for o, _ in ds if o.startswith('\\True ')) <= 3:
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
