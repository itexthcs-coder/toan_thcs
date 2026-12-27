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

def bt_dang11_p2_b2_c5_hh6(self):
    # Dạng 11: Hoàn thiện đường gấp khúc trên lưới ô vuông để có cả trục đối xứng và tâm đối xứng (TikZ)
    k = random.choice([1, 2, 3, 4, 5])
    chu = random.choice([('A', 'B', 'C', 'D', 'E'), ('M', 'N', 'P', 'Q', 'R')])
    p0, p1, p2, p3, p4 = chu

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.65, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=1cm, gray!40, very thin] (-3.5,-2.5) grid (3.5,2.5);\n'
        '\\draw[line width=0.9pt, dashed] (-3.5,0)--(3.5,0) node[right] {$d_1$};\n'
        '\\draw[line width=0.9pt, dashed] (0,-2.5)--(0,2.5) node[above] {$d_2$};\n'
        '\\draw[line width=1.4pt] (0,2)--(1,2)--(1,1)--(3,1)--(3,0);\n'
        '\\fill (0,0) circle (1.3pt) node[below left] {$O$};\n'
        '\\fill (0,2) circle (1pt) node[above left] {$%s$};\n'
        '\\fill (1,2) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (1,1) circle (1pt) node[below left] {$%s$};\n'
        '\\fill (3,1) circle (1pt) node[above right] {$%s$};\n'
        '\\fill (3,0) circle (1pt) node[below right] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
        % (p0, p1, p2, p3, p4)
    )

    noidungcauhoi = (
        'Trên lưới ô vuông có độ dài mỗi cạnh ô vuông bằng $%s\\text{ cm}$, cho đường gấp khúc $%s%s%s%s%s$ và hai đường thẳng vuông góc $d_1, d_2$ cắt nhau tại $O$ (như hình vẽ). Bạn An muốn vẽ thêm các đoạn thẳng để tạo thành một hình khép kín nhận cả $d_1, d_2$ làm trục đối xứng. Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (k, p0, p1, p2, p3, p4, tikz)
    )

    area = 16 * k * k
    perim = 20 * k

    l1 = [
        ('\\True Hình khép kín thu được sau khi hoàn thiện có tâm đối xứng là giao điểm $O$ của $d_1$ và $d_2$',
         'Đúng. Do hình nhận hai đường thẳng vuông góc $d_1, d_2$ làm hai trục đối xứng nên hình cũng nhận giao điểm $O$ của chúng làm tâm đối xứng.'),
        ('Hình khép kín thu được có hai trục đối xứng $d_1, d_2$ nhưng không có tâm đối xứng',
         'Sai. Hình nhận hai đường thẳng vuông góc $d_1, d_2$ làm trục đối xứng thì luôn nhận giao điểm $O$ của $d_1$ và $d_2$ làm tâm đối xứng.')
    ]
    l2 = [
        ('\\True Điểm đối xứng với $%s$ qua tâm $O$ nằm cách $d_2$ sang bên trái $3$ ô và cách $d_1$ xuống dưới $1$ ô' % (p3),
         'Đúng. Điểm $%s$ cách $d_2$ sang phải $3$ ô và cách $d_1$ lên trên $1$ ô nên điểm đối xứng với $%s$ qua $O$ cách $d_2$ sang trái $3$ ô và cách $d_1$ xuống dưới $1$ ô.' % (p3, p3)),
        ('Điểm đối xứng với $%s$ qua tâm $O$ nằm cách $d_2$ sang bên trái $3$ ô và cách $d_1$ lên trên $1$ ô' % (p3),
         'Sai. Điểm cách $d_2$ sang trái $3$ ô và cách $d_1$ lên trên $1$ ô là điểm đối xứng với $%s$ qua trục $d_2$, còn qua tâm $O$ phải ở phía dưới $d_1$ ($1$ ô).' % (p3))
    ]
    l3 = [
        ('\\True Chu vi của hình khép kín thu được bằng $%s\\text{ cm}$' % (perim),
         'Đúng. Đường gấp khúc $%s%s%s%s%s$ gồm $1 + 1 + 2 + 1 = 5$ cạnh ô vuông, có độ dài $5 \\cdot %s = %s\\text{ cm}$. Khi lấy đối xứng qua $d_1$ và $d_2$ để được $4$ phần bằng nhau, chu vi hình khép kín là $4 \\cdot %s = %s\\text{ cm}$.' % (p0, p1, p2, p3, p4, k, 5 * k, 5 * k, perim)),
        ('Chu vi của hình khép kín thu được bằng $%s\\text{ cm}$' % (perim + 4 * k),
         'Sai. Đường gấp khúc ở một góc phần tư dài $5$ cạnh ô vuông nên cả hình khép kín gồm $4 \\cdot 5 = 20$ cạnh ô vuông, suy ra chu vi bằng $20 \\cdot %s = %s\\text{ cm}$.' % (k, perim))
    ]
    l4 = [
        ('\\True Diện tích của hình khép kín thu được bằng $%s\\text{ cm}^2$' % (area),
         'Đúng. Phần hình giới hạn bởi đường gấp khúc với $d_1, d_2$ ở một góc phần tư gồm $1 \\cdot 2 + 2 \\cdot 1 = 4$ ô vuông. Cả hình khép kín gồm $4 \\cdot 4 = 16$ ô vuông nên diện tích bằng $16 \\cdot %s^2 = %s\\text{ cm}^2$.' % (k, area)),
        ('Diện tích của hình khép kín thu được bằng $%s\\text{ cm}^2$' % (8 * k * k),
         'Sai. Mỗi góc phần tư chứa $4$ ô vuông nên toàn bộ hình gồm $16$ ô vuông, diện tích phải là $16 \\cdot %s^2 = %s\\text{ cm}^2$.' % (k, area))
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
