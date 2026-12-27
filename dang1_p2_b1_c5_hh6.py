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

def bt_dang1_p2_b1_c5_hh6(self):
    # Dạng 1: Phân tích tính đối xứng của hình vuông và đường tròn đồng tâm (TikZ)
    ten = random.choice(['ABCD', 'MNPQ', 'EFGH'])
    d0, d1, d2, d3 = ten[0], ten[1], ten[2], ten[3]
    a = random.choice([4, 6, 8, 10, 12])
    nua = a // 2
    loai_tron = random.choice(['nội tiếp hình vuông', 'ngoại tiếp hình vuông'])
    if loai_tron == 'nội tiếp hình vuông':
        r_tron = nua
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (%s) at (-1.5,1.5);\n'
            '\\coordinate (%s) at (1.5,1.5);\n'
            '\\coordinate (%s) at (1.5,-1.5);\n'
            '\\coordinate (%s) at (-1.5,-1.5);\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
            '\\draw[line width=1pt] (O) circle (1.5);\n'
            '\\fill (O) circle (1.2pt) node[below right] {$O$};\n'
            '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
            '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (d0, d1, d2, d3, d0, d1, d2, d3, d0, d0, d1, d1, d2, d2, d3, d3)
        )
        mota_r = 'Hình tròn tâm $O$ %s cạnh $%s\\text{ cm}$ có bán kính bằng $\\dfrac{%s}{2} = %s\\text{ cm}$.' % (loai_tron, a, a, r_tron)
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.75, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (%s) at (-1.4,1.4);\n'
            '\\coordinate (%s) at (1.4,1.4);\n'
            '\\coordinate (%s) at (1.4,-1.4);\n'
            '\\coordinate (%s) at (-1.4,-1.4);\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt] (%s)--(%s)--(%s)--(%s)--cycle;\n'
            '\\draw[line width=1pt] (O) circle (1.98);\n'
            '\\fill (O) circle (1.2pt) node[below right] {$O$};\n'
            '\\fill (%s) circle (1pt) node[above left] {$%s$};\n'
            '\\fill (%s) circle (1pt) node[above right] {$%s$};\n'
            '\\fill (%s) circle (1pt) node[below right] {$%s$};\n'
            '\\fill (%s) circle (1pt) node[below left] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
            % (d0, d1, d2, d3, d0, d1, d2, d3, d0, d0, d1, d1, d2, d2, d3, d3)
        )
        mota_r = 'Cả hình vuông $%s$ và hình tròn đều nhận tâm $O$ làm tâm chung.' % (ten)

    noidungcauhoi = (
        'Cho hình $(H)$ gồm hình vuông $%s$ có độ dài cạnh $%s\\text{ cm}$ và hình tròn tâm $O$ %s (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (ten, a, loai_tron, tikz)
    )

    l1 = [
        ('\\True Riêng hình vuông $%s$ có đúng $4$ trục đối xứng' % (ten),
         'Đúng. Hình vuông $%s$ có đúng $4$ trục đối xứng (hai đường chéo và hai đường thẳng đi qua trung điểm các cặp cạnh đối diện).' % (ten)),
        ('Riêng hình vuông $%s$ chỉ có $2$ trục đối xứng' % (ten),
         'Sai. Hình vuông $%s$ có $4$ trục đối xứng, gồm $2$ đường chéo và $2$ đường thẳng đi qua trung điểm các cặp cạnh đối diện.' % (ten))
    ]
    l2 = [
        ('\\True Hình $(H)$ (gồm cả hình vuông và hình tròn) có đúng $4$ trục đối xứng',
         'Đúng. Mọi trục đối xứng của hình vuông đều đi qua tâm $O$ nên cũng là trục đối xứng của hình tròn; ngược lại các đường kính khác của hình tròn không phải là trục đối xứng của hình vuông. Vậy hình $(H)$ có $4$ trục đối xứng.'),
        ('Hình $(H)$ (gồm cả hình vuông và hình tròn) có vô số trục đối xứng',
         'Sai. Hình tròn có vô số trục đối xứng nhưng hình vuông chỉ có $4$ trục đối xứng, nên cả hình $(H)$ chỉ có $4$ trục đối xứng chung.')
    ]
    l3 = [
        ('\\True Khi gấp hình $(H)$ theo đường thẳng chứa đường chéo $%s%s$, đỉnh $%s$ chồng khít lên đỉnh $%s$' % (d0, d2, d1, d3),
         'Đúng. Đường thẳng $%s%s$ là một trục đối xứng của hình vuông $%s$ và cũng đi qua tâm $O$ của hình tròn, nên khi gấp theo $%s%s$, hai đỉnh $%s$ và $%s$ trùng khít nhau.' % (d0, d2, ten, d0, d2, d1, d3)),
        ('Đường thẳng chứa đường chéo $%s%s$ không phải là trục đối xứng của hình $(H)$' % (d0, d2),
         'Sai. Đường thẳng $%s%s$ vừa là trục đối xứng của hình vuông vừa đi qua tâm $O$ của hình tròn nên là một trục đối xứng của hình $(H)$.' % (d0, d2))
    ]
    l4 = [
        ('\\True Khi gấp hình $(H)$ theo trục đối xứng đi qua trung điểm của $%s%s$ và $%s%s$, đỉnh $%s$ chồng khít lên đỉnh $%s$' % (d0, d1, d2, d3, d0, d1),
         'Đúng. %s Trục đối xứng đi qua trung điểm của $%s%s$ và $%s%s$ biến hai đỉnh $%s$ và $%s$ chồng khít lên nhau.' % (mota_r, d0, d1, d2, d3, d0, d1)),
        ('Chu vi của hình vuông $%s$ bằng $%s\\text{ cm}$' % (ten, 2 * a),
         'Sai. Hình vuông $%s$ cạnh $%s\\text{ cm}$ có chu vi là $4 \\cdot %s = %s\\text{ cm}$, không phải $%s\\text{ cm}$.' % (ten, a, a, 4 * a, 2 * a))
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
