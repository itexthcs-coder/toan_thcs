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

def bt_dang2_p2_b1_c5_hh6(self):
    # Dạng 2: Phân tích tính đối xứng của hình thoi có độ dài hai đường chéo cho trước (TikZ)
    ten = random.choice(['ABCD', 'MNPQ', 'EFGH'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    p = random.choice([3, 4, 5, 6])
    q = random.choice([2, 4, 5, 7, 8])
    while q == p:
        q = random.choice([2, 4, 5, 7, 8])
    ac = 2 * p
    bd = 2 * q
    dt = (ac * bd) // 2
    dt_nua = dt // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (%s) at (-2.4,0);\n'
        '\\coordinate (%s) at (0,1.5);\n'
        '\\coordinate (%s) at (2.4,0);\n'
        '\\coordinate (%s) at (0,-1.5);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
        '\\draw[line width=1pt, dashed] (%s)--(%s);\n'
        '\\draw[line width=1pt, dashed] (%s)--(%s);\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\fill (%s) circle (1pt) node[left] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[above] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[right] {$%s$};\n'
        '\\fill (%s) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (d0, d1, d2, d3, d0, d1, d2, d3, d0, d2, d1, d3, d0, d0, d1, d1, d2, d2, d3, d3)
    )

    noidungcauhoi = (
        'Cho hình thoi $%s$ có hai đường chéo $%s%s = %s\\text{ cm}$ và $%s%s = %s\\text{ cm}$ cắt nhau tại $O$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (ten, d0, d2, ac, d1, d3, bd, tikz)
    )

    l1 = [
        ('\\True Hình thoi $%s$ có đúng $2$ trục đối xứng là đường thẳng $%s%s$ và đường thẳng $%s%s$' % (ten, d0, d2, d1, d3),
         'Đúng. Vì $%s%s = %s\\text{ cm} \\neq %s%s = %s\\text{ cm}$ nên hình thoi $%s$ không là hình vuông, do đó có đúng $2$ trục đối xứng là hai đường thẳng chứa hai đường chéo $%s%s$ và $%s%s$.' % (d0, d2, ac, d1, d3, bd, ten, d0, d2, d1, d3)),
        ('Hình thoi $%s$ có $4$ trục đối xứng vì có bốn cạnh bằng nhau' % (ten),
         'Sai. Vì $%s%s \\neq %s%s$, hình thoi $%s$ không phải hình vuông nên chỉ có $2$ trục đối xứng là hai đường chéo, không có $4$ trục.' % (d0, d2, d1, d3, ten))
    ]
    l2 = [
        ('\\True Đường thẳng đi qua trung điểm hai cạnh đối $%s%s$ và $%s%s$ không phải là trục đối xứng của hình thoi $%s$' % (d0, d1, d2, d3, ten),
         'Đúng. Với hình thoi không là hình vuông, các đường thẳng nối trung điểm hai cạnh đối diện không chia hình thành hai phần chồng khít khi gấp nên không phải trục đối xứng.'),
        ('Đường thẳng đi qua trung điểm hai cạnh đối $%s%s$ và $%s%s$ là một trục đối xứng của hình thoi $%s$' % (d0, d1, d2, d3, ten),
         'Sai. Hình thoi có hai đường chéo khác độ dài ($%s\\text{ cm} \\neq %s\\text{ cm}$) không nhận đường nối trung điểm hai cạnh đối làm trục đối xứng.' % (ac, bd))
    ]
    l3 = [
        ('\\True Khi gấp hình theo trục đối xứng $%s%s$, điểm $%s$ chồng khít lên điểm $%s$ và $O%s = O%s = %s\\text{ cm}$' % (d0, d2, d1, d3, d1, d3, q),
         'Đúng. Khi gấp theo $%s%s$, hai đỉnh $%s$ và $%s$ trùng khít lên nhau, hai đoạn $O%s$ và $O%s$ bằng nhau và cùng bằng $\\dfrac{%s}{2} = %s\\text{ cm}$.' % (d0, d2, d1, d3, d1, d3, bd, q)),
        ('Khi gấp hình theo trục đối xứng $%s%s$, đoạn $O%s$ có độ dài bằng $%s\\text{ cm}$' % (d1, d3, d0, ac),
         'Sai. Điểm $O$ là giao điểm hai đường chéo nên $O%s = \\dfrac{%s%s}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$, không phải $%s\\text{ cm}$.' % (d0, d0, d2, ac, p, ac))
    ]
    l4 = [
        ('\\True Trục đối xứng $%s%s$ chia hình thoi $%s$ thành hai tam giác có diện tích bằng nhau và cùng bằng $%s\\text{ cm}^2$' % (d0, d2, ten, dt_nua),
         'Đúng. Diện tích hình thoi $%s$ là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$. Vì trục đối xứng $%s%s$ chia hình thoi thành hai tam giác chồng khít nhau nên diện tích mỗi tam giác là $\\dfrac{%s}{2} = %s\\text{ cm}^2$.' % (ten, ac, bd, dt, d0, d2, dt, dt_nua)),
        ('Diện tích hình thoi $%s$ bằng $%s\\text{ cm}^2$' % (ten, ac * bd),
         'Sai. Diện tích hình thoi $%s$ là $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$, không phải $%s\\text{ cm}^2$.' % (ten, ac, bd, dt, ac * bd))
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
