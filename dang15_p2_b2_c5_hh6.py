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

def bt_dang15_p2_b2_c5_hh6(self):
    # Dạng 15: Lấy điểm đối xứng qua tâm O trên lưới ô vuông tạo hình bình hành (TikZ)
    k = random.choice([1, 2, 3, 4, 5])
    area_abcd = 16 * k * k
    area_oab = 4 * k * k

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1cm, gray!40, very thin] (-4,-3) grid (4,3);\n'
        '\\draw[line width=0.8pt, dashed] (-4,0)--(4,0) (0,-3)--(0,3);\n'
        '\\draw[line width=1.1pt] (-3,2)--(1,2);\n'
        '\\fill (0,0) circle (1.3pt) node[below right] {$O$};\n'
        '\\fill (-3,2) circle (1.3pt) node[above left] {$A$};\n'
        '\\fill (1,2) circle (1.3pt) node[above right] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Trên lưới ô vuông có mỗi ô vuông cạnh bằng $%s\\text{ cm}$, cho ba điểm $O, A, B$ như hình vẽ. Gọi $C$ là điểm đối xứng với $A$ qua tâm $O$, và $D$ là điểm đối xứng với $B$ qua tâm $O$. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (k, tikz)
    )

    l1 = [
        ('\\True Điểm $C$ nằm cách $O$ sang phải $3$ ô và xuống dưới $2$ ô; điểm $D$ nằm cách $O$ sang trái $1$ ô và xuống dưới $2$ ô',
         'Đúng. Vì $A$ cách $O$ sang trái $3$ ô và lên trên $2$ ô nên điểm đối xứng $C$ qua $O$ cách $O$ sang phải $3$ ô và xuống dưới $2$ ô. Tương tự, $B$ cách $O$ sang phải $1$ ô và lên trên $2$ ô nên $D$ cách $O$ sang trái $1$ ô và xuống dưới $2$ ô.'),
        ('Điểm $C$ nằm cách $O$ sang phải $3$ ô và lên trên $2$ ô; điểm $D$ nằm cách $O$ sang trái $1$ ô và lên trên $2$ ô',
         'Sai. Hai vị trí đó là điểm đối xứng qua đường thẳng đứng đi qua $O$, còn đối xứng qua tâm $O$ phải đổi ngược cả hướng trái/phải và lên/xuống.')
    ]
    l2 = [
        ('\\True Tứ giác $ABCD$ là một hình bình hành nhận $O$ làm tâm đối xứng',
         'Đúng. Tâm $O$ là trung điểm của hai đường chéo $AC$ và $BD$ nên tứ giác $ABCD$ là hình bình hành có tâm đối xứng là $O$.'),
        ('Tứ giác $ABCD$ là một hình chữ nhật nhận $O$ làm tâm đối xứng',
         'Sai. Cạnh $AB$ nằm ngang còn cạnh $AD$ đi xiên (từ trái $3$ ô lên $2$ ô sang trái $1$ ô xuống $2$ ô), không vuông góc với $AB$, nên $ABCD$ chỉ là hình bình hành, không phải hình chữ nhật.')
    ]
    l3 = [
        ('\\True Diện tích của tứ giác $ABCD$ bằng $%s\\text{ cm}^2$' % (area_abcd),
         'Đúng. Hình bình hành $ABCD$ có đáy $AB = 4 \\cdot %s = %s\\text{ cm}$ và chiều cao (khoảng cách giữa $AB$ và $CD$) là $4 \\cdot %s = %s\\text{ cm}$, nên diện tích là $%s \\cdot %s = %s\\text{ cm}^2$.' % (k, 4 * k, k, 4 * k, 4 * k, 4 * k, area_abcd)),
        ('Diện tích của tứ giác $ABCD$ bằng $%s\\text{ cm}^2$' % (8 * k * k),
         'Sai. Đáy $AB = %s\\text{ cm}$ và chiều cao bằng $%s\\text{ cm}$ (gồm $4$ ô từ $AB$ xuống $CD$), nên diện tích hình bình hành $ABCD$ là $%s \\cdot %s = %s\\text{ cm}^2$.' % (4 * k, 4 * k, 4 * k, 4 * k, area_abcd))
    ]
    l4 = [
        ('\\True Diện tích tam giác $OAB$ bằng $%s\\text{ cm}^2$ và bằng $\\dfrac{1}{4}$ diện tích tứ giác $ABCD$' % (area_oab),
         'Đúng. Tam giác $OAB$ có đáy $AB = %s\\text{ cm}$ và chiều cao từ $O$ đến $AB$ bằng $2 \\cdot %s = %s\\text{ cm}$, nên diện tích bằng $\\dfrac{%s \\cdot %s}{2} = %s\\text{ cm}^2 = \\dfrac{1}{4} \\cdot %s\\text{ cm}^2$.' % (4 * k, k, 2 * k, 4 * k, 2 * k, area_oab, area_abcd)),
        ('Diện tích tam giác $OAB$ bằng $%s\\text{ cm}^2$ và bằng $\\dfrac{1}{2}$ diện tích tứ giác $ABCD$' % (2 * area_oab),
         'Sai. Diện tích tam giác $OAB$ là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$, chỉ bằng $\\dfrac{1}{4}$ diện tích hình bình hành $ABCD$.' % (4 * k, 2 * k, area_oab))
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
