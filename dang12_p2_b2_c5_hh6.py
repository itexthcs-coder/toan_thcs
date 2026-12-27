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

def bt_dang12_p2_b2_c5_hh6(self):
    # Dạng 12: Phân tích bài toán gấp giấy hai lần vuông góc cắt chữ cái có tâm đối xứng (TikZ)
    a = random.choice([6, 8, 10])
    b = random.choice([4, 5])
    u = random.choice([2, 3, 4])
    v = random.choice([2, 3])
    while u >= a:
        u = 2
    while v >= b:
        v = 2

    L = 2 * a
    W = 2 * b
    area_rem = 4 * (a * b - u * v)
    perim_rem = 4 * a + 4 * b + 4 * u

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(4.0,0)--(4.0,2.4)--(0,2.4)--cycle;\n'
        '\\fill[black!18] (2.2,0)--(4.0,0)--(4.0,1.3)--(2.2,1.3)--cycle;\n'
        '\\draw[line width=1pt, dashed] (2.2,0)--(2.2,1.3)--(4.0,1.3);\n'
        '\\draw[line width=1.4pt] (0,0)--(0,2.4);\n'
        '\\draw[line width=1.4pt] (0,0)--(4.0,0);\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$O$};\n'
        '\\node[below] at (1.0,-0.08) {Nếp gấp $2$};\n'
        '\\node[left] at (0,1.2) {Nếp gấp $1$};\n'
        '\\node at (3.1,0.65) {Cắt bỏ};\n'
        '\\draw[<->, thin] (0,2.65)--(4.0,2.65) node[midway, above] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (4.25,0)--(4.25,2.4) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (2.2,-0.35)--(4.0,-0.35) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (1.95,0)--(1.95,1.3) node[midway, left] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a, b, u, v)
    )

    noidungcauhoi = (
        'Từ một tờ giấy hình chữ nhật, bạn Bình gấp đôi hai lần liên tiếp theo hai đường thẳng vuông góc cắt nhau tại tâm $O$ của tờ giấy để được một hình chữ nhật nhỏ kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, rồi cắt bỏ phần hình chữ nhật kích thước $%s\\text{ cm} \\times %s\\text{ cm}$ ở góc dưới bên phải (phần tô màu trong hình vẽ) và mở hết giấy ra. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, b, u, v, tikz)
    )

    l1 = [
        ('\\True Hình nhận được sau khi mở giấy ra có dạng chữ cái $I$ (viết in hoa), có tâm đối xứng là $O$ và có $2$ trục đối xứng',
         'Đúng. Khi mở tờ giấy theo hai nếp gấp vuông góc, phần giấy còn lại có dạng chữ $I$ cân đối, nhận hai nếp gấp làm $2$ trục đối xứng và nhận giao điểm $O$ của chúng làm tâm đối xứng.'),
        ('Hình nhận được sau khi mở giấy ra có $2$ trục đối xứng là hai nếp gấp nhưng không có tâm đối xứng',
         'Sai. Hai nếp gấp vuông góc đều là trục đối xứng của hình tạo thành nên giao điểm $O$ của chúng là tâm đối xứng của hình.')
    ]
    l2 = [
        ('\\True Kích thước ban đầu của tờ giấy hình chữ nhật là $%s\\text{ cm} \\times %s\\text{ cm}$' % (L, W),
         'Đúng. Vì gấp đôi hai lần theo hai phương vuông góc nên chiều dài và chiều rộng ban đầu của tờ giấy gấp đôi kích thước sau khi gấp: $2 \\cdot %s = %s\\text{ cm}$ và $2 \\cdot %s = %s\\text{ cm}$.' % (a, L, b, W)),
        ('Kích thước ban đầu của tờ giấy hình chữ nhật là $%s\\text{ cm} \\times %s\\text{ cm}$' % (L, b),
         'Sai. Mỗi chiều đều bị gấp đôi nên kích thước ban đầu phải là $(2 \\cdot %s)\\text{ cm} \\times (2 \\cdot %s)\\text{ cm} = %s\\text{ cm} \\times %s\\text{ cm}$.' % (a, b, L, W))
    ]
    l3 = [
        ('\\True Diện tích phần giấy còn lại sau khi mở hết ra là $%s\\text{ cm}^2$' % (area_rem),
         'Đúng. Tờ giấy gấp có $4$ lớp, diện tích mỗi lớp còn lại là $%s \\cdot %s - %s \\cdot %s = %s\\text{ cm}^2$. Vậy tổng diện tích phần giấy còn lại là $4 \\cdot %s = %s\\text{ cm}^2$.' % (a, b, u, v, a * b - u * v, a * b - u * v, area_rem)),
        ('Diện tích phần giấy còn lại sau khi mở hết ra là $%s\\text{ cm}^2$' % (4 * a * b - u * v),
         'Sai. Khi cắt phần giấy $4$ lớp kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, tổng diện tích bị cắt bỏ là $4 \\cdot %s = %s\\text{ cm}^2$, nên phần còn lại có diện tích $%s - %s = %s\\text{ cm}^2$.' % (u, v, u * v, 4 * u * v, 4 * a * b, 4 * u * v, area_rem))
    ]
    l4 = [
        ('\\True Chu vi của hình chữ $I$ thu được sau khi mở giấy ra bằng $%s\\text{ cm}$' % (perim_rem),
         'Đúng. So với hình chữ nhật ban đầu có chu vi $2(%s + %s) = %s\\text{ cm}$, ở mỗi bên trái và phải đều lõm vào thêm $2$ đoạn ngang dài $%s\\text{ cm}$, nên chu vi tăng thêm $4 \\cdot %s = %s\\text{ cm}$, bằng $%s\\text{ cm}$.' % (L, W, 4 * (a + b), u, u, 4 * u, perim_rem)),
        ('Chu vi của hình chữ $I$ thu được sau khi mở giấy ra bằng $%s\\text{ cm}$' % (4 * (a + b)),
         'Sai. Khi cắt lõm hai bên, chu vi tăng thêm $4 \\cdot %s = %s\\text{ cm}$ so với chu vi hình chữ nhật ban đầu, nên chu vi mới bằng $%s\\text{ cm}$.' % (u, 4 * u, perim_rem))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        ds = [(a1, lg1), (a2, lg2), (a3, lg3), (a4, lg4)]
        count_true_answers = sum(1 for opt, _ in ds if opt.startswith('\\True'))
        if 1 <= count_true_answers <= 3:
            break

    random.shuffle(ds)
    sa = [opt for opt, _ in ds]
    ss = [lg for _, lg in ds]

    loigiai = ''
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
