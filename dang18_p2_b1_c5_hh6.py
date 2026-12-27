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

def bt_dang18_p2_b1_c5_hh6(self):
    # Dạng 18: Bài toán thực tế quy hoạch sân trường có bồn hoa hình thoi đối xứng trục (TikZ)
    a = random.choice([12, 14, 16, 18])
    b = random.choice([8, 10])
    while b >= a:
        b = 8
    d1 = random.choice([6, 8])
    d2 = random.choice([4, 6])
    while d2 >= d1:
        d2 = 4

    dt_san = a * b
    dt_hoa = (d1 * d2) // 2
    dt_gach = dt_san - dt_hoa

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2.7,1.6);\n'
        '\\coordinate (B) at (2.7,1.6);\n'
        '\\coordinate (C) at (2.7,-1.6);\n'
        '\\coordinate (D) at (-2.7,-1.6);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill[black!15] (-1.5,0)--(0,0.9)--(1.5,0)--(0,-0.9)--cycle;\n'
        '\\draw[line width=1pt] (-1.5,0)--(0,0.9)--(1.5,0)--(0,-0.9)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (-2.9,0)--(2.9,0) node[right] {$d_1$};\n'
        '\\draw[line width=0.9pt, dashed] (0,-1.8)--(0,1.8) node[above] {$d_2$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một khoảng sân trường hình chữ nhật $ABCD$ có chiều dài $%s\\text{ m}$ và chiều rộng $%s\\text{ m}$. Nhà trường thiết kế hai lối đi nhỏ dọc theo hai trục đối xứng $d_1, d_2$ của sân và xây ở chính giữa một bồn hoa hình thoi có hai đường chéo nằm trên $d_1, d_2$ với độ dài lần lượt là $%s\\text{ m}$ và $%s\\text{ m}$ (như hình vẽ). Phần sân còn lại xung quanh bồn hoa được lát gạch. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, b, d1, d2, tikz)
    )

    l1 = [
        ('\\True Hai đường thẳng $d_1$ và $d_2$ là hai trục đối xứng của toàn bộ bản thiết kế sân vườn trên',
         'Đúng. Hai đường $d_1, d_2$ lần lượt đi qua trung điểm các cặp cạnh đối diện của sân hình chữ nhật và đồng thời chứa hai đường chéo của bồn hoa hình thoi, nên là hai trục đối xứng của cả bản thiết kế.'),
        ('Đường chéo $AC$ của sân là một trục đối xứng của toàn bộ bản thiết kế sân vườn trên',
         'Sai. Vì $%s\\text{ m} \\neq %s\\text{ m}$, khi gấp theo $AC$ hai phần của sân hình chữ nhật không chồng khít lên nhau.' % (a, b))
    ]
    l2 = [
        ('\\True Các đỉnh của bồn hoa hình thoi nằm trên hai đường thẳng $d_1$ và $d_2$, cách tâm sân lần lượt là $%s\\text{ m}$ và $%s\\text{ m}$' % (d1 // 2, d2 // 2),
         'Đúng. Tâm của hình thoi trùng với giao điểm $d_1$ và $d_2$, nên bốn đỉnh cách tâm một nửa mỗi đường chéo, tức là $\\dfrac{%s}{2} = %s\\text{ m}$ và $\\dfrac{%s}{2} = %s\\text{ m}$.' % (d1, d1 // 2, d2, d2 // 2)),
        ('Hai đỉnh đối diện của bồn hoa trên đường $d_1$ cách tâm sân một khoảng là $%s\\text{ m}$' % (d1),
         'Sai. Đường chéo nằm trên $d_1$ dài $%s\\text{ m}$ nên mỗi đỉnh cách tâm sân $\\dfrac{%s}{2} = %s\\text{ m}$.' % (d1, d1, d1 // 2))
    ]
    l3 = [
        ('\\True Diện tích bồn hoa hình thoi bằng $%s\\text{ m}^2$' % (dt_hoa),
         'Đúng. Diện tích bồn hoa hình thoi là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ m}^2$.' % (d1, d2, dt_hoa)),
        ('Diện tích bồn hoa hình thoi bằng $%s\\text{ m}^2$' % (d1 * d2),
         'Sai. Diện tích hình thoi phải bằng nửa tích hai đường chéo, tức là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ m}^2$.' % (d1, d2, dt_hoa))
    ]
    l4 = [
        ('\\True Diện tích phần sân được lát gạch bằng $%s\\text{ m}^2$' % (dt_gach),
         'Đúng. Diện tích cả sân là $%s \\cdot %s = %s\\text{ m}^2$, trừ đi diện tích bồn hoa $%s\\text{ m}^2$ còn lại $%s - %s = %s\\text{ m}^2$.' % (a, b, dt_san, dt_hoa, dt_san, dt_hoa, dt_gach)),
        ('Diện tích phần sân được lát gạch bằng $%s\\text{ m}^2$' % (dt_san),
         'Sai. Cần trừ đi diện tích bồn hoa ở giữa ($%s\\text{ m}^2$), nên phần lát gạch là $%s\\text{ m}^2$.' % (dt_hoa, dt_gach))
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
