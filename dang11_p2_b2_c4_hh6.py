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


def count_true_answers(answers):
    return sum('\\True' in ans for ans in answers)

def bt_dang11_p2_b2_c4_hh6(self):
    L = random.choice([8, 10, 12, 14, 16])
    W = random.choice([4, 6])
    dt_hcn = L * W
    dt_ht = dt_hcn // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.9, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,2.2); \\coordinate (B) at (3.6,2.2);\n'
        '\\coordinate (C) at (3.6,0); \\coordinate (D) at (0,0);\n'
        '\\coordinate (M) at (1.8,2.2); \\coordinate (N) at (3.6,1.1);\n'
        '\\coordinate (P) at (1.8,0); \\coordinate (Q) at (0,1.1);\n'
        '\\coordinate (O) at (1.8,1.1);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1pt, dashed] (M)--(P) (Q)--(N);\n'
        '\\fill (A) circle (1pt) node[above left] {$A$}; \\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[below right] {$C$}; \\fill (D) circle (1pt) node[below left] {$D$};\n'
        '\\fill (M) circle (1pt) node[above] {$M$}; \\fill (N) circle (1pt) node[right] {$N$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$}; \\fill (Q) circle (1pt) node[left] {$Q$};\n'
        '\\fill (O) circle (1pt) node[below right] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}, AD = %s\\text{ cm}$. Lấy $M, N, P, Q$ lần lượt là điểm chính giữa của bốn cạnh $AB, BC, CD, DA$ thì tứ giác $MNPQ$ là một hình thoi có hai đường chéo cắt nhau tại $O$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s' % (L, W, tikz))

    l1 = [
        '\\True Độ dài đường chéo $QN$ bằng $%s\\text{ cm}$ và độ dài đường chéo $MP$ bằng $%s\\text{ cm}$' % (L, W),
        'Độ dài đường chéo $QN$ bằng $%s\\text{ cm}$' % (W)
    ]
    lg1 = ('Đoạn $QN$ nối trung điểm hai cạnh đối $AD, BC$ nên $QN = AB = %s\\text{ cm}$; đoạn $MP$ nối trung điểm hai cạnh đối $AB, CD$ nên $MP = AD = %s\\text{ cm}$.' % (L, W))

    l2 = [
        '\\True Hai đường chéo $MP$ và $QN$ vuông góc với nhau tại $O$, tức là $\\widehat{MON} = 90^\\circ$',
        'Hai đường chéo $MP$ và $QN$ không vuông góc với nhau'
    ]
    lg2 = ('Vì $MNPQ$ là hình thoi nên hai đường chéo $MP$ và $QN$ vuông góc với nhau tại $O$.')

    l3 = [
        '\\True Tứ giác $AMOQ$ là hình chữ nhật có chiều dài $%s\\text{ cm}$ và chiều rộng $%s\\text{ cm}$' % (L // 2, W // 2),
        'Tứ giác $AMOQ$ là hình thoi có cạnh $%s\\text{ cm}$' % (L // 2)
    ]
    lg3 = ('Tứ giác $AMOQ$ có $\\widehat{A} = \\widehat{AMO} = \\widehat{AQO} = \\widehat{MOQ} = 90^\\circ$ nên là hình chữ nhật có hai kích thước là $AM = %s : 2 = %s\\text{ (cm)}$ và $AQ = %s : 2 = %s\\text{ (cm)}$.' % (L, L // 2, W, W // 2))

    l4 = [
        '\\True Diện tích hình thoi $MNPQ$ bằng một nửa diện tích hình chữ nhật $ABCD$ và bằng $%s\\text{ cm}^2$' % (dt_ht),
        'Diện tích hình thoi $MNPQ$ bằng $%s\\text{ cm}^2$' % (dt_hcn)
    ]
    lg4 = ('Trong mỗi hình chữ nhật nhỏ như $AMOQ$, đoạn $MQ$ chia đôi diện tích hình chữ nhật nhỏ đó, nên diện tích hình thoi $MNPQ$ bằng một nửa diện tích hình chữ nhật $ABCD$: $(%s \\cdot %s) : 2 = %s\\text{ (cm}^2\\text{)}$.' % (L, W, dt_ht))

    while True:
        a1 = random.choice(l1)
        a2 = random.choice(l2)
        a3 = random.choice(l3)
        a4 = random.choice(l4)
        answers = [a1, a2, a3, a4]
        if 1 <= count_true_answers(answers) <= 3:
            break

    combined = list(zip([a1, a2, a3, a4], [lg1, lg2, lg3, lg4]))
    random.shuffle(combined)
    shuffled_answers, shuffled_solutions = zip(*combined)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers[0]) + '}\n'
               '{' + str(shuffled_answers[1]) + '}\n'
               '{' + str(shuffled_answers[2]) + '}\n'
               '{' + str(shuffled_answers[3]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions[0]) + '\n'
               '\\item ' + str(shuffled_solutions[1]) + '\n'
               '\\item ' + str(shuffled_solutions[2]) + '\n'
               '\\item ' + str(shuffled_solutions[3]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
