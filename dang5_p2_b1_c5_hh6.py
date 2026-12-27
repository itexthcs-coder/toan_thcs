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

def bt_dang5_p2_b1_c5_hh6(self):
    # Dạng 5: Phân tích tính đối xứng của đoạn thẳng và góc qua trục đối xứng (TikZ)
    loai = random.choice(['doan_thang', 'goc'])

    if loai == 'doan_thang':
        seg = random.choice(['AB', 'MN', 'PQ'])
        x, y = seg[0], seg[1]
        m = random.choice(['I', 'K', 'H'])
        nua = random.choice([3, 4, 5, 6, 7])
        dai = 2 * nua
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (%s) at (0,1);\n'
            '\\coordinate (%s) at (2.2,1);\n'
            '\\coordinate (%s) at (4.4,1);\n'
            '\\draw[line width=1pt] (%s)--(%s);\n'
            '\\draw[line width=1pt, dashed] (2.2,-0.2)--(2.2,2.2) node[above] {$d$};\n'
            '\\draw[line width=0.8pt] (2.2,1.2)--(2.4,1.2)--(2.4,1);\n'
            '\\fill (%s) circle (1.2pt) node[left] {$%s$};\n'
            '\\fill (%s) circle (1.2pt) node[below right] {$%s$};\n'
            '\\fill (%s) circle (1.2pt) node[right] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (x, m, y, x, y, x, x, m, m, y, y)
        )
        noidungcauhoi = (
            'Cho đoạn thẳng $%s = %s\\text{ cm}$ có $%s$ là trung điểm. Đường thẳng $d$ đi qua $%s$ và vuông góc với $%s$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
            % (seg, dai, m, m, seg, tikz)
        )
        l1 = [
            ('\\True Đường thẳng $d$ là một trục đối xứng của đoạn thẳng $%s$' % (seg),
             'Đúng. Đường thẳng $d$ đi qua trung điểm $%s$ và vuông góc với $%s$ nên khi gấp đoạn thẳng theo $d$, hai phần $%s%s$ và $%s%s$ chồng khít lên nhau.' % (m, seg, x, m, y, m)),
            ('Đường thẳng $d$ không phải là trục đối xứng của đoạn thẳng $%s$' % (seg),
             'Sai. Đường thẳng đi qua trung điểm và vuông góc với đoạn thẳng là trục đối xứng của đoạn thẳng đó.')
        ]
        l2 = [
            ('\\True Khi gấp đoạn thẳng $%s$ theo đường thẳng $d$, đầu mút $%s$ trùng khít với đầu mút $%s$' % (seg, x, y),
             'Đúng. Vì $%s$ là trung điểm của $%s$ và $d \\perp %s$ tại $%s$ nên khi gấp theo $d$, $%s$ trùng với $%s$.' % (m, seg, seg, m, x, y)),
            ('Khi gấp đoạn thẳng $%s$ theo đường thẳng $d$, điểm $%s$ không thay đổi vị trí nhưng điểm $%s$ không trùng với $%s$' % (seg, m, x, y),
             'Sai. Vì $%s%s = %s%s = %s\\text{ cm}$ và $d \\perp %s$ nên khi gấp theo $d$, $%s$ chồng khít lên $%s$.' % (m, x, m, y, nua, seg, x, y))
        ]
        l3 = [
            ('\\True Độ dài các đoạn thẳng $%s%s = %s%s = %s\\text{ cm}$' % (x, m, y, m, nua),
             'Đúng. Vì $%s$ là trung điểm của $%s = %s\\text{ cm}$ nên $%s%s = %s%s = \\dfrac{%s}{2} = %s\\text{ cm}$.' % (m, seg, dai, x, m, y, m, dai, nua)),
            ('Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (x, m, dai),
             'Sai. Độ dài $%s%s = \\dfrac{%s}{2} = %s\\text{ cm}$, không phải $%s\\text{ cm}$.' % (x, m, dai, nua, dai))
        ]
        l4 = [
            ('\\True Mọi đường thẳng đi qua $%s$ nhưng không vuông góc với $%s$ đều không phải trục đối xứng của đoạn thẳng $%s$' % (m, seg, seg),
             'Đúng. Nếu đường thẳng đi qua $%s$ mà không vuông góc với $%s$ (và không trùng với $%s$) thì khi gấp hai nửa không chồng khít lên nhau.' % (m, seg, seg)),
            ('Bất kì đường thẳng nào đi qua trung điểm $%s$ đều là trục đối xứng của đoạn thẳng $%s$' % (m, seg),
             'Sai. Một đường thẳng đi qua $%s$ nhưng không vuông góc với $%s$ (và không chứa đoạn $%s$) sẽ không làm hai phần của đoạn thẳng chồng khít khi gấp.' % (m, seg, seg))
        ]
    else:
        alpha = random.choice([25, 30, 35, 40, 45, 50])
        tong = 2 * alpha
        d_canh = random.choice([4, 5, 6, 8])
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (32:3.2);\n'
            '\\coordinate (B) at (-32:3.2);\n'
            '\\draw[line width=1pt] (O)--(32:4.0) node[above right] {$x$};\n'
            '\\draw[line width=1pt] (O)--(-32:4.0) node[below right] {$y$};\n'
            '\\draw[line width=1pt, dashed] (O)--(4.2,0) node[right] {$z$};\n'
            '\\fill (O) circle (1.2pt) node[left] {$O$};\n'
            '\\fill (A) circle (1.2pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1.2pt) node[below left] {$B$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho góc $\\widehat{xOy} = %s^\\circ$ có tia $Oz$ là tia phân giác. Lấy điểm $A$ trên tia $Ox$ và điểm $B$ trên tia $Oy$ sao cho $OA = OB = %s\\text{ cm}$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
            % (tong, d_canh, tikz)
        )
        l1 = [
            ('\\True Đường thẳng chứa tia $Oz$ là trục đối xứng của góc $\\widehat{xOy}$',
             'Đúng. Vì $Oz$ là tia phân giác nên $\\widehat{xOz} = \\widehat{yOz} = %s^\\circ$. Khi gấp góc theo $Oz$, hai cạnh $Ox$ và $Oy$ chồng khít lên nhau.' % (alpha)),
            ('Đường thẳng chứa tia $Ox$ là trục đối xứng của góc $\\widehat{xOy}$',
             'Sai. Trục đối xứng của góc $\\widehat{xOy}$ là đường thẳng chứa tia phân giác $Oz$, không phải cạnh $Ox$.')
        ]
        l2 = [
            ('\\True Số đo góc $\\widehat{xOz}$ bằng $%s^\\circ$' % (alpha),
             'Đúng. Vì $Oz$ là tia phân giác của $\\widehat{xOy} = %s^\\circ$ nên $\\widehat{xOz} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.' % (tong, tong, alpha)),
            ('Số đo góc $\\widehat{xOz}$ bằng $%s^\\circ$' % (tong),
             'Sai. Tia phân giác $Oz$ chia góc thành hai góc bằng nhau nên $\\widehat{xOz} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.' % (tong, alpha))
        ]
        l3 = [
            ('\\True Khi gấp hình theo đường thẳng chứa tia $Oz$, điểm $A$ chồng khít lên điểm $B$',
             'Đúng. Khi gấp theo $Oz$, tia $Ox$ trùng khít tia $Oy$, mà $OA = OB = %s\\text{ cm}$ nên điểm $A$ trùng khít điểm $B$.' % (d_canh)),
            ('Khi gấp hình theo đường thẳng chứa tia $Oz$, điểm $A$ không trùng lên điểm $B$ vì $OA = OB$',
             'Sai. Chính nhờ $Ox$ trùng $Oy$ và $OA = OB$ nên điểm $A$ trùng khít lên điểm $B$ khi gấp theo $Oz$.')
        ]
        l4 = [
            ('\\True Đường thẳng chứa tia $Oz$ cũng là trục đối xứng của đoạn thẳng $AB$',
             'Đúng. Vì điểm $A$ chồng khít lên điểm $B$ khi gấp theo đường thẳng $Oz$ nên đường thẳng $Oz$ đi qua trung điểm của $AB$ và vuông góc với $AB$, tức là trục đối xứng của $AB$.'),
            ('Đường thẳng chứa tia $Oz$ là trục đối xứng của góc $\\widehat{xOy}$ nhưng không phải trục đối xứng của đoạn thẳng $AB$',
             'Sai. Vì $OA = OB$ nên tam giác $OAB$ cân tại $O$, tia phân giác $Oz$ đi qua trung điểm $AB$ và vuông góc với $AB$, nên đường thẳng $Oz$ cũng là trục đối xứng của $AB$.')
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
