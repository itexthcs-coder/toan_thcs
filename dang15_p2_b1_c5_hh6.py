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

def bt_dang15_p2_b1_c5_hh6(self):
    # Dạng 15: Phân tích tính đối xứng của hình chữ nhật khoét lỗ hình thoi đồng tâm (TikZ)
    a = random.choice([10, 12, 14, 16])
    b = random.choice([6, 8])
    while b >= a:
        b = 6
    d1 = random.choice([6, 8])
    d2 = random.choice([4, 6])
    while d2 >= d1 or d1 >= a or d2 >= b:
        d1 = 6
        d2 = 4

    dt_hcn = a * b
    dt_thoi = (d1 * d2) // 2
    dt_con = dt_hcn - dt_thoi

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2.6,1.6);\n'
        '\\coordinate (B) at (2.6,1.6);\n'
        '\\coordinate (C) at (2.6,-1.6);\n'
        '\\coordinate (D) at (-2.6,-1.6);\n'
        '\\fill[black!15] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill[white] (-1.4,0)--(0,0.9)--(1.4,0)--(0,-0.9)--cycle;\n'
        '\\draw[line width=1pt] (-1.4,0)--(0,0.9)--(1.4,0)--(0,-0.9)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (-2.9,0)--(2.9,0);\n'
        '\\draw[line width=0.8pt, dashed] (0,-1.9)--(0,1.9);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Từ một tấm bìa hình chữ nhật $ABCD$ kích thước $%s\\text{ cm} \\times %s\\text{ cm}$, người ta khoét bỏ ở chính giữa một lỗ hình thoi có hai đường chéo nằm dọc theo hai trục đối xứng của hình chữ nhật với độ dài lần lượt là $%s\\text{ cm}$ và $%s\\text{ cm}$ để tạo thành hình $(H)$ (phần tô xám như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, b, d1, d2, tikz)
    )

    l1 = [
        ('\\True Hình $(H)$ có đúng $2$ trục đối xứng là hai đường thẳng đi qua trung điểm các cặp cạnh đối diện của $ABCD$',
         'Đúng. Hai đường thẳng đi qua trung điểm các cặp cạnh đối diện của hình chữ nhật $ABCD$ cũng chính là hai đường chéo của hình thoi bị khoét, nên cả hai đều là trục đối xứng của phần tô xám $(H)$.'),
        ('Hình $(H)$ có $4$ trục đối xứng vì vừa chứa hình chữ nhật vừa chứa hình thoi',
         'Sai. Hình chữ nhật $ABCD$ ($%s\\text{ cm} \\neq %s\\text{ cm}$) và hình thoi ($%s\\text{ cm} \\neq %s\\text{ cm}$) cùng có chung đúng $2$ trục đối xứng.' % (a, b, d1, d2))
    ]
    l2 = [
        ('\\True Đường thẳng chứa đường chéo $AC$ không phải là trục đối xứng của hình $(H)$',
         'Đúng. Vì $%s\\text{ cm} \\neq %s\\text{ cm}$ nên $AC$ không phải là trục đối xứng của hình chữ nhật $ABCD$ và cũng không phải trục đối xứng của hình thoi ở giữa.' % (a, b)),
        ('Đường thẳng chứa đường chéo $AC$ là một trục đối xứng của hình $(H)$',
         'Sai. Khi gấp hình theo đường chéo $AC$, đỉnh $B$ không trùng với đỉnh $D$ nên $AC$ không phải trục đối xứng của $(H)$.')
    ]
    l3 = [
        ('\\True Diện tích phần lỗ hình thoi bị khoét đi bằng $%s\\text{ cm}^2$' % (dt_thoi),
         'Đúng. Diện tích hình thoi có hai đường chéo $%s\\text{ cm}$ và $%s\\text{ cm}$ là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (d1, d2, d1, d2, dt_thoi)),
        ('Diện tích phần lỗ hình thoi bị khoét đi bằng $%s\\text{ cm}^2$' % (d1 * d2),
         'Sai. Diện tích hình thoi bằng nửa tích hai đường chéo: $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (d1, d2, dt_thoi))
    ]
    l4 = [
        ('\\True Diện tích phần bìa tô xám $(H)$ còn lại bằng $%s\\text{ cm}^2$' % (dt_con),
         'Đúng. Diện tích hình chữ nhật $ABCD$ là $%s \\cdot %s = %s\\text{ cm}^2$, nên diện tích hình $(H)$ là $%s - %s = %s\\text{ cm}^2$.' % (a, b, dt_hcn, dt_hcn, dt_thoi, dt_con)),
        ('Diện tích phần bìa tô xám $(H)$ còn lại bằng $%s\\text{ cm}^2$' % (dt_hcn - d1 * d2),
         'Sai. Diện tích hình $(H)$ bằng $%s - %s = %s\\text{ cm}^2$.' % (dt_hcn, dt_thoi, dt_con))
    ]

    while True:
        a1, lg1 = random.choice(l1)
        a2, lg2 = random.choice(l2)
        a3, lg3 = random.choice(l3)
        a4, lg4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= sum('\\True' in x for x in answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    sa, ss = zip(*combined)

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
