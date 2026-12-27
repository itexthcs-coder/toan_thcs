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

def bt_dang17_p2_b2_c5_hh6(self):
    # Dạng 17: Bài toán thực tế gấp giấy vuông cắt họa tiết bát giác đối xứng tâm và trục (TikZ)
    a = random.choice([5, 6, 8, 10])
    u = random.choice([2, 3, 4])
    while u >= a:
        u = 2

    L = 2 * a
    area_cut_1 = 0.5 * u * u
    area_cut_4 = 2 * u * u
    area_rem = 4 * a * a - area_cut_4

    def fmt(val):
        if abs(val - round(val)) < 1e-9:
            return str(int(round(val)))
        return str(round(val, 2)).replace('.', ',')

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1pt] (0,0)--(2.5,0)--(2.5,2.5)--(0,2.5)--cycle;\n'
        '\\fill[black!18] (1.3,2.5)--(2.5,2.5)--(2.5,1.3)--cycle;\n'
        '\\draw[line width=1pt, dashed] (1.3,2.5)--(2.5,1.3);\n'
        '\\draw[line width=1.4pt] (0,0)--(0,2.5);\n'
        '\\draw[line width=1.4pt] (0,0)--(2.5,0);\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$O$};\n'
        '\\node[above] at (1.25,0.08) {Nếp gấp ngang};\n'
        '\\node[left] at (0,1.25) {Nếp gấp dọc};\n'
        '\\node at (2.15,2.15) {Bỏ};\n'
        '\\draw[<->, thin] (0,-0.38)--(2.5,-0.38) node[midway, below] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (1.3,2.75)--(2.5,2.75) node[midway, above] {$%s\\text{ cm}$};\n'
        '\\draw[<->, thin] (2.75,1.3)--(2.75,2.5) node[midway, right] {$%s\\text{ cm}$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (a, u, u)
    )

    noidungcauhoi = (
        'Trong giờ thực hành thủ công, bạn Chi lấy một tờ giấy màu hình vuông, gấp đôi hai lần liên tiếp theo hai nếp gấp vuông góc tại tâm $O$ của tờ giấy để thu được một hình vuông nhỏ cạnh $%s\\text{ cm}$, rồi cắt bỏ góc tam giác vuông cân có hai cạnh góc vuông đều bằng $%s\\text{ cm}$ (phần tô màu trong hình vẽ) và mở hết giấy ra để làm tấm lót trang trí. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, u, tikz)
    )

    l1 = [
        ('\\True Tấm lót thu được khi mở giấy ra là một hình $8$ cạnh có tâm đối xứng là giao điểm $O$ của hai nếp gấp',
         'Đúng. Khi mở tờ giấy gấp $4$ lớp ra, bốn góc hình vuông đều bị cắt mất bốn tam giác vuông cân bằng nhau, tạo thành một hình $8$ cạnh cân đối nhận tâm $O$ làm tâm đối xứng.'),
        ('Tấm lót thu được khi mở giấy ra là một hình $8$ cạnh nhưng không có tâm đối xứng',
         'Sai. Bốn phần bị cắt đối xứng qua cả hai nếp gấp vuông góc nên hình thu được nhận giao điểm $O$ của hai nếp gấp làm tâm đối xứng.')
    ]
    l2 = [
        ('\\True Tấm lót thu được có đúng $4$ trục đối xứng',
         'Đúng. Ngoài $2$ trục đối xứng là hai nếp gấp ngang và dọc, vì hai cạnh góc vuông cắt đi đều bằng $%s\\text{ cm}$ trên hình vuông nên hai đường chéo của tờ giấy vuông ban đầu cũng là trục đối xứng, tổng cộng có $4$ trục đối xứng.' % (u)),
        ('Tấm lót thu được chỉ có đúng $2$ trục đối xứng là hai đường nếp gấp',
         'Sai. Do tờ giấy ban đầu là hình vuông và phần cắt ở góc là tam giác vuông cân nên hai đường chéo của hình vuông ban đầu cũng là trục đối xứng, tức hình có $4$ trục đối xứng.')
    ]
    l3 = [
        ('\\True Diện tích tờ giấy hình vuông ban đầu trước khi cắt là $%s\\text{ cm}^2$' % (4 * a * a),
         'Đúng. Cạnh tờ giấy hình vuông ban đầu dài $2 \\cdot %s = %s\\text{ cm}$, nên diện tích ban đầu là $%s^2 = %s\\text{ cm}^2$.' % (a, L, L, 4 * a * a)),
        ('Diện tích tờ giấy hình vuông ban đầu trước khi cắt là $%s\\text{ cm}^2$' % (2 * a * a),
         'Sai. Gấp đôi hai lần theo hai phương vuông góc tạo hình vuông cạnh $%s\\text{ cm}$, nên tờ giấy ban đầu có cạnh $%s\\text{ cm}$ và diện tích $%s^2 = %s\\text{ cm}^2$.' % (a, L, L, 4 * a * a))
    ]
    l4 = [
        ('\\True Diện tích phần giấy màu dùng làm tấm lót sau khi cắt bỏ $4$ góc bằng $%s\\text{ cm}^2$' % (area_rem),
         'Đúng. Diện tích một tam giác vuông cân bị cắt ở một lớp là $\\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2$. Tổng diện tích $4$ lớp bị cắt là $4 \\cdot %s = %s\\text{ cm}^2$, nên phần còn lại có diện tích $%s - %s = %s\\text{ cm}^2$.' % (u, u, fmt(area_cut_1), fmt(area_cut_1), area_cut_4, 4 * a * a, area_cut_4, area_rem)),
        ('Diện tích phần giấy màu dùng làm tấm lót sau khi cắt bỏ $4$ góc bằng $%s\\text{ cm}^2$' % (4 * a * a - u * u),
         'Sai. Mỗi góc bị cắt bỏ có diện tích $%s\\text{ cm}^2$, cả $4$ góc bị cắt bỏ tổng diện tích $4 \\cdot %s = %s\\text{ cm}^2$, nên phần còn lại bằng $%s - %s = %s\\text{ cm}^2$.' % (fmt(area_cut_1), fmt(area_cut_1), area_cut_4, 4 * a * a, area_cut_4, area_rem))
    ]

    while True:
        a1o, lg1 = random.choice(l1)
        a2o, lg2 = random.choice(l2)
        a3o, lg3 = random.choice(l3)
        a4o, lg4 = random.choice(l4)
        ds = [(a1o, lg1), (a2o, lg2), (a3o, lg3), (a4o, lg4)]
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
