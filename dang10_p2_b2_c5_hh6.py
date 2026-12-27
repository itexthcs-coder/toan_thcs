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

def bt_dang10_p2_b2_c5_hh6(self):
    # Dạng 10: Ghép hai tam giác vuông đối xứng qua trung điểm O của cạnh huyền tạo hình chữ nhật (TikZ)
    a = random.choice([6, 8, 10])
    b = random.choice([3, 4, 5])
    while b >= a:
        b = 4
    dt_hcn = a * b
    dt_tg = dt_hcn // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.2);\n'
        '\\coordinate (B) at (3.8,2.2);\n'
        '\\coordinate (C) at (3.8,0);\n'
        '\\coordinate (D) at (0,0);\n'
        '\\coordinate (O) at (1.9,1.1);\n'
        '\\fill[black!12] (A)--(B)--(C)--cycle;\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=0.9pt, dashed] (A)--(C);\n'
        '\\fill (O) circle (1.4pt) node[below left] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho tam giác $ABC$ vuông tại $B$ có hai cạnh góc vuông $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Quay tam giác $ABC$ một nửa vòng quanh trung điểm $O$ của cạnh $AC$, ta được tam giác $CDA$ ghép vừa khít tạo thành hình chữ nhật $ABCD$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, b, tikz)
    )

    l1 = [
        ('\\True Điểm $O$ là tâm đối xứng của hình chữ nhật $ABCD$',
         'Đúng. Điểm $O$ là trung điểm đường chéo $AC$ (cũng là giao điểm hai đường chéo) nên $O$ là tâm đối xứng của hình chữ nhật $ABCD$.'),
        ('Đường thẳng chứa đường chéo $AC$ là một trục đối xứng của hình chữ nhật $ABCD$',
         'Sai. Do $AB = %s\\text{ cm} \\neq BC = %s\\text{ cm}$ nên khi gấp hình chữ nhật $ABCD$ theo đường chéo $AC$, đỉnh $B$ không chồng khít lên đỉnh $D$.' % (a, b))
    ]
    l2 = [
        ('\\True Diện tích tam giác $ABC$ bằng $%s\\text{ cm}^2$ và diện tích hình chữ nhật $ABCD$ bằng $%s\\text{ cm}^2$' % (dt_tg, dt_hcn),
         'Đúng. Hai tam giác $ABC$ và $CDA$ chồng khít lên nhau nên có diện tích bằng nhau: $S_{\\Delta ABC} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$, và $S_{ABCD} = %s \\cdot %s = %s\\text{ cm}^2$.' % (a, b, dt_tg, a, b, dt_hcn)),
        ('Diện tích hình chữ nhật $ABCD$ bằng $%s\\text{ cm}^2$' % (dt_tg),
         'Sai. $%s\\text{ cm}^2$ là diện tích của một tam giác vuông $ABC$; diện tích hình chữ nhật $ABCD$ gấp đôi, bằng $%s\\text{ cm}^2$.' % (dt_tg, dt_hcn))
    ]
    l3 = [
        ('\\True Nếu góc $\\widehat{BAC} = 30^\\circ$ thì góc $\\widehat{ACD}$ cũng bằng $30^\\circ$',
         'Đúng. Khi quay tam giác $ABC$ một nửa vòng quanh $O$, góc $\\widehat{BAC}$ chồng khít lên góc $\\widehat{DCA}$, nên $\\widehat{ACD} = \\widehat{BAC} = 30^\\circ$.'),
        ('Khi quay tam giác $ABC$ một nửa vòng quanh $O$, cạnh $AB$ chồng khít lên cạnh $AD$',
         'Sai. Khi quay nửa vòng quanh $O$, đỉnh $A$ trùng $C$ và đỉnh $B$ trùng $D$ nên cạnh $AB$ chồng khít lên cạnh $CD$ (không phải $AD$).')
    ]
    l4 = [
        ('\\True Hình chữ nhật $ABCD$ có đúng $2$ trục đối xứng là hai đường thẳng đi qua $O$ và vuông góc với các cặp cạnh đối diện',
         'Đúng. Vì $AB > BC$, hình chữ nhật $ABCD$ có đúng $2$ trục đối xứng đi qua trung điểm các cặp cạnh đối diện (đều đi qua tâm $O$).'),
        ('Chu vi hình chữ nhật $ABCD$ bằng $%s\\text{ cm}$' % (a + b),
         'Sai. Chu vi hình chữ nhật $ABCD$ là $2 \\cdot (%s + %s) = %s\\text{ cm}$.' % (a, b, 2 * (a + b)))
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
