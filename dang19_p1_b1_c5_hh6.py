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

def bt_dang19_p1_b1_c5_hh6(self):
    # Dạng 19: Tính độ dài đoạn thẳng hoặc chu vi dựa vào tính chồng khít qua trục đối xứng (TikZ)
    dang = random.choice(['tg_can_cv', 'htc_cv', 'hcn_canh'])

    if dang == 'tg_can_cv':
        a = random.choice([5, 6, 7, 8, 9])
        b = random.choice([2, 3, 4])
        while 2 * b >= 2 * a:
            b = random.choice([2, 3])
        ans = 2 * a + 2 * b
        w_pool = [a + b, 2 * a + b, a + 2 * b, ans + 2, ans - 2]
        wrongs = []
        for w in w_pool:
            if w != ans and w > 0 and w not in wrongs:
                wrongs.append(w)
            if len(wrongs) == 3:
                break
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (M) at (2,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (A) at (2,3);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt, dashed] (2,-0.4)--(2,3.5) node[above] {$d$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (M) circle (1pt) node[below right] {$M$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho tam giác $ABC$ nhận đường thẳng $d$ đi qua $A$ và trung điểm $M$ của $BC$ làm trục đối xứng (như hình vẽ). Biết $AB = %s$ cm và $MB = %s$ cm. Chu vi của tam giác $ABC$ bằng bao nhiêu?\n%s'
            % (a, b, tikz)
        )
        loigiai = (
            'Khi gấp tam giác $ABC$ theo trục đối xứng $d$, cạnh $AB$ chồng khít lên cạnh $AC$ và đoạn $MB$ chồng khít lên đoạn $MC$.\\\\'
            'Suy ra $AC = AB = %s$ cm và $MC = MB = %s$ cm, nên $BC = 2 \\cdot %s = %s$ cm.\\\\'
            'Chu vi tam giác $ABC$ là: $%s + %s + %s = %s$ (cm).'
            % (a, b, b, 2 * b, a, a, 2 * b, ans)
        )
    elif dang == 'htc_cv':
        am = random.choice([2, 3, 4])
        nd = random.choice([4, 5, 6])
        ad = random.choice([4, 5, 6])
        ans = 2 * am + 2 * nd + 2 * ad
        w_pool = [am + nd + ad, 2 * am + 2 * nd + ad, am + nd + 2 * ad, ans + 4, ans - 2]
        wrongs = []
        for w in w_pool:
            if w != ans and w > 0 and w not in wrongs:
                wrongs.append(w)
            if len(wrongs) == 3:
                break
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (N) at (2.4,0);\n'
            '\\coordinate (C) at (4.8,0);\n'
            '\\coordinate (B) at (3.6,2.2);\n'
            '\\coordinate (M) at (2.4,2.2);\n'
            '\\coordinate (A) at (1.2,2.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (2.4,-0.4)--(2.4,2.7) node[above] {$d$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (N) circle (1pt) node[below right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình thang cân $ABCD$ ($AB // CD$) có trục đối xứng $d$ đi qua trung điểm $M$ của $AB$ và trung điểm $N$ của $CD$. Biết $AM = %s$ cm, $ND = %s$ cm và cạnh bên $AD = %s$ cm. Chu vi của hình thang cân $ABCD$ là:\n%s'
            % (am, nd, ad, tikz)
        )
        loigiai = (
            'Khi gấp hình theo trục đối xứng $d$, nửa bên trái chồng khít lên nửa bên phải nên $MB = AM = %s$ cm, $NC = ND = %s$ cm và $BC = AD = %s$ cm.\\\\'
            'Do đó $AB = %s$ cm, $CD = %s$ cm. Chu vi hình thang cân $ABCD$ là: $%s + %s + %s + %s = %s$ (cm).'
            % (am, nd, ad, 2 * am, 2 * nd, 2 * am, 2 * nd, ad, ad, ans)
        )
    else:
        am = random.choice([3, 4, 5, 6])
        ad = random.choice([3, 4, 5, 7])
        while ad == 2 * am:
            ad = random.choice([3, 4, 5, 7])
        cv = 2 * (2 * am + ad)
        ans = ad
        w_pool = [cv // 2 - am, 2 * am, ad + 2, max(1, ad - 1), ad + 3]
        wrongs = []
        for w in w_pool:
            if w != ans and w > 0 and w not in wrongs:
                wrongs.append(w)
            if len(wrongs) == 3:
                break
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (N) at (2.4,0);\n'
            '\\coordinate (C) at (4.8,0);\n'
            '\\coordinate (B) at (4.8,2.4);\n'
            '\\coordinate (M) at (2.4,2.4);\n'
            '\\coordinate (A) at (0,2.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (2.4,-0.4)--(2.4,2.9) node[above] {$d$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (M) circle (1pt) node[above right] {$M$};\n'
            '\\fill (N) circle (1pt) node[below right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình chữ nhật $ABCD$ có trục đối xứng $d$ đi qua trung điểm $M$ của $AB$ và trung điểm $N$ của $CD$. Biết $AM = %s$ cm và chu vi hình chữ nhật $ABCD$ bằng $%s$ cm. Độ dài cạnh $AD$ bằng:\n%s'
            % (am, cv, tikz)
        )
        loigiai = (
            'Vì $d$ là trục đối xứng nên $MB = AM = %s$ cm, suy ra $AB = 2 \\cdot %s = %s$ cm.\\\\'
            'Nửa chu vi hình chữ nhật là $\\dfrac{%s}{2} = %s$ cm. Vậy $AD = %s - %s = %s$ cm.'
            % (am, am, 2 * am, cv, cv // 2, cv // 2, 2 * am, ans)
        )

    da = '$%s$ cm' % (ans)
    das1 = '$%s$ cm' % (wrongs[0])
    das2 = '$%s$ cm' % (wrongs[1])
    das3 = '$%s$ cm' % (wrongs[2])

    list_1 = ['\\True ' + str(da), str(das1), str(das2), str(das3)]
    random.shuffle(list_1)

    content = (
        '\\begin{minipage}{\\textwidth} \n' +
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\choice \n' +
        '{' + str(list_1[0]) + '}\n' +
        '{' + str(list_1[1]) + '}\n' +
        '{' + str(list_1[2]) + '}\n' +
        '{' + str(list_1[3]) + '}\n' +
        '\\loigiai{' + str(loigiai) + '}\n' +
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content
