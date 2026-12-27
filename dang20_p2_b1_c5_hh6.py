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

def bt_dang20_p2_b1_c5_hh6(self):
    # Dạng 20: Bài toán thực tế lát gạch hoa văn đối xứng trục trên nền nhà (TikZ)
    a = random.choice([15, 20, 25, 30])
    canh = 2 * a
    so_vien = random.choice([4, 9, 16, 20])
    dt_vien = canh * canh
    dt_hoa_1 = dt_vien // 2
    dt_hoa_tong = so_vien * dt_hoa_1

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-1.5,1.5);\n'
        '\\coordinate (B) at (1.5,1.5);\n'
        '\\coordinate (C) at (1.5,-1.5);\n'
        '\\coordinate (D) at (-1.5,-1.5);\n'
        '\\coordinate (M) at (0,1.5);\n'
        '\\coordinate (N) at (1.5,0);\n'
        '\\coordinate (P) at (0,-1.5);\n'
        '\\coordinate (Q) at (-1.5,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill[black!18] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$};\n'
        '\\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Một loại gạch lát nền hình vuông $ABCD$ có cạnh bằng $%s\\text{ cm}$. Trên bề mặt mỗi viên gạch có in hoa văn tô xám là tứ giác $MNPQ$ với $M, N, P, Q$ lần lượt là trung điểm các cạnh $AB, BC, CD, DA$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (canh, tikz)
    )

    l1 = [
        ('\\True Mỗi viên gạch có $4$ trục đối xứng là hai đường thẳng $AC, BD$ và hai đường thẳng $MP, NQ$',
         'Đúng. Hai đường chéo $AC, BD$ và hai đường nối trung điểm cặp cạnh đối $MP, NQ$ đều chia cả hình vuông $ABCD$ và tứ giác $MNPQ$ thành hai phần chồng khít lên nhau.'),
        ('Mỗi viên gạch chỉ có đúng $2$ trục đối xứng là hai đường thẳng $MP$ và $NQ$',
         'Sai. Ngoài $MP$ và $NQ$, hai đường chéo $AC$ và $BD$ cũng là trục đối xứng của cả hình vuông $ABCD$ và hình vuông $MNPQ$.')
    ]
    l2 = [
        ('\\True Tứ giác $MNPQ$ có bốn cạnh bằng nhau và hai đường chéo $MP, NQ$ bằng nhau (cùng bằng $%s\\text{ cm}$)' % (canh),
         'Đúng. Theo tính chất đối xứng, bốn tam giác vuông ở bốn góc bằng nhau nên $MN = NP = PQ = QM$, và $MP = NQ = %s\\text{ cm}$ (nên $MNPQ$ là hình vuông).' % (canh)),
        ('Tứ giác $MNPQ$ là hình thoi có hai đường chéo không bằng nhau',
         'Sai. Hai đường chéo $MP$ và $NQ$ lần lượt bằng cạnh $AD$ và cạnh $AB$, tức là cùng bằng $%s\\text{ cm}$.' % (canh))
    ]
    l3 = [
        ('\\True Diện tích phần hoa văn $MNPQ$ trên mỗi viên gạch bằng $%s\\text{ cm}^2$' % (dt_hoa_1),
         'Đúng. Bốn tam giác trắng ở bốn góc đối xứng và ghép lại vừa khít bằng diện tích $MNPQ$, hoặc tính trực tiếp $S_{MNPQ} = \\dfrac{1}{2} \\cdot MP \\cdot NQ = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (canh, canh, dt_hoa_1)),
        ('Diện tích phần hoa văn $MNPQ$ chiếm $\\dfrac{1}{4}$ diện tích mỗi viên gạch',
         'Sai. Diện tích hoa văn là $%s\\text{ cm}^2$, chiếm đúng $\\dfrac{1}{2}$ diện tích viên gạch ($%s\\text{ cm}^2$).' % (dt_hoa_1, dt_vien))
    ]
    l4 = [
        ('\\True Khi dùng $%s$ viên gạch loại này để lát nền thì tổng diện tích phần hoa văn tô xám là $%s\\text{ cm}^2$' % (so_vien, dt_hoa_tong),
         'Đúng. Tổng diện tích phần hoa văn trên $%s$ viên gạch là $%s \\cdot %s = %s\\text{ cm}^2$.' % (so_vien, so_vien, dt_hoa_1, dt_hoa_tong)),
        ('Khi ghép khít $4$ viên gạch giống nhau thành một hình vuông lớn kích thước $2 \\times 2$ viên gạch thì mảng ghép mới không còn trục đối xứng nào',
         'Sai. Mảng ghép $2 \\times 2$ các viên gạch vuông đối xứng như trên vẫn tạo thành hình vuông lớn có $4$ trục đối xứng.')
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
