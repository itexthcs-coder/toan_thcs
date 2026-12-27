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

def bt_dang4_p2_b1_c5_hh6(self):
    # Dạng 4: Phân tích hình chữ nhật chia bởi hai trục đối xứng (TikZ)
    ten = random.choice(['ABCD', 'MNPQ'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    a = random.choice([4, 5, 6, 7])
    b = random.choice([2, 3])
    while b >= a:
        b = random.choice([2, 3])
    ab = 2 * a
    bc = 2 * b
    dt_lon = ab * bc
    dt_nho = a * b
    cv_nho = 2 * (a + b)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (0,2.4);\n'
        '\\coordinate (%s) at (4.8,2.4);\n'
        '\\coordinate (%s) at (4.8,0);\n'
        '\\coordinate (%s) at (0,0);\n'
        '\\coordinate (E) at (2.4,2.4);\n'
        '\\coordinate (F) at (4.8,1.2);\n'
        '\\coordinate (G) at (2.4,0);\n'
        '\\coordinate (H) at (0,1.2);\n'
        '\\coordinate (O) at (2.4,1.2);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=1pt, dashed] (2.4,-0.3)--(2.4,2.7);\n'
        '\\draw[line width=1pt, dashed] (-0.3,1.2)--(5.1,1.2);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (E) circle (1pt) node[above right] {$E$};\n'
        '\\fill (F) circle (1pt) node[above right] {$F$};\n'
        '\\fill (G) circle (1pt) node[below right] {$G$};\n'
        '\\fill (H) circle (1pt) node[above left] {$H$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d0, d1, d2, d3, d0, d1, d2, d3, d0, d0, d1, d1, d2, d2, d3, d3)
    )

    noidungcauhoi = (
        'Cho hình chữ nhật $%s$ có $%s%s = %s\\text{ cm}$, $%s%s = %s\\text{ cm}$. Gọi $E, F, G, H$ lần lượt là trung điểm của các cạnh $%s%s, %s%s, %s%s, %s%s$ và $O$ là giao điểm của $EG$ với $FH$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (ten, d0, d1, ab, d1, d2, bc, d0, d1, d1, d2, d2, d3, d3, d0, tikz)
    )

    l1 = [
        ('\\True Hai đường thẳng $EG$ và $FH$ là hai trục đối xứng duy nhất của hình chữ nhật $%s$' % (ten),
         'Đúng. Hình chữ nhật $%s$ có hai kích thước khác nhau ($%s\\text{ cm} \\neq %s\\text{ cm}$) nên chỉ có đúng $2$ trục đối xứng là đường thẳng $EG$ và đường thẳng $FH$.' % (ten, ab, bc)),
        ('Hình chữ nhật $%s$ có $4$ trục đối xứng là $EG, FH, %s%s$ và $%s%s$' % (ten, d0, d2, d1, d3),
         'Sai. Vì $%s%s \\neq %s%s$ nên hai đường chéo $%s%s$ và $%s%s$ không phải là trục đối xứng của hình chữ nhật $%s$.' % (d0, d1, d1, d2, d0, d2, d1, d3, ten))
    ]
    l2 = [
        ('\\True Chu vi của hình chữ nhật $%sEOH$ bằng $%s\\text{ cm}$, bằng đúng một nửa chu vi hình chữ nhật $%s$' % (d0, cv_nho, ten),
         'Đúng. Ta có $%sE = %s\\text{ cm}$, $%sH = %s\\text{ cm}$ nên chu vi hình chữ nhật $%sEOH$ là $2(%s + %s) = %s\\text{ cm}$. Chu vi hình chữ nhật $%s$ là $2(%s + %s) = %s\\text{ cm}$. Vậy chu vi hình nhỏ bằng nửa chu vi hình lớn.' % (d0, a, d0, b, d0, a, b, cv_nho, ten, ab, bc, 2 * cv_nho)),
        ('Chu vi của hình chữ nhật $%sEOH$ bằng $\\dfrac{1}{4}$ chu vi hình chữ nhật $%s$' % (d0, ten),
         'Sai. Diện tích hình chữ nhật $%sEOH$ bằng $\\dfrac{1}{4}$ diện tích $%s$, còn chu vi của nó bằng $%s\\text{ cm}$, bằng $\\dfrac{1}{2}$ chu vi $%s$.' % (d0, ten, cv_nho, ten))
    ]
    l3 = [
        ('\\True Hai trục đối xứng $EG$ và $FH$ chia hình chữ nhật $%s$ thành $4$ phần bằng nhau, mỗi phần có diện tích $%s\\text{ cm}^2$' % (ten, dt_nho),
         'Đúng. Diện tích hình chữ nhật $%s$ là $%s \\cdot %s = %s\\text{ cm}^2$, bốn phần chồng khít bằng nhau nên mỗi phần có diện tích $\\dfrac{%s}{4} = %s\\text{ cm}^2$.' % (ten, ab, bc, dt_lon, dt_lon, dt_nho)),
        ('Diện tích hình chữ nhật $%sEOH$ bằng $%s\\text{ cm}^2$' % (d0, 2 * dt_nho),
         'Sai. Hình chữ nhật $%sEOH$ có hai cạnh là $%s\\text{ cm}$ và $%s\\text{ cm}$ nên diện tích là $%s \\cdot %s = %s\\text{ cm}^2$.' % (d0, a, b, a, b, dt_nho))
    ]
    l4 = [
        ('\\True Mỗi hình chữ nhật nhỏ (chẳng hạn $%sEOH$) cũng có đúng $2$ trục đối xứng' % (d0),
         'Đúng. Vì $a = %s\\text{ cm} \\neq b = %s\\text{ cm}$ nên mỗi hình chữ nhật nhỏ không phải hình vuông, do đó cũng có đúng $2$ trục đối xứng.' % (a, b)),
        ('Đường thẳng $%sO$ là trục đối xứng của hình chữ nhật $%s$' % (d0, ten),
         'Sai. Điểm $%s$, $O$, $%s$ thẳng hàng trên đường chéo $%s%s$, mà đường chéo của hình chữ nhật không vuông không phải là trục đối xứng.' % (d0, d2, d0, d2))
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
