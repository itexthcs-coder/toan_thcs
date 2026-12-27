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

def bt_dang3_p2_b2_c5_hh6(self):
    # Dạng 3: Hình chữ nhật và hình thoi nối trung điểm bốn cạnh có chung tâm đối xứng O (TikZ)
    a = random.choice([8, 10, 12, 14])
    b = random.choice([4, 6])
    while b >= a:
        b = 4
    s_hcn = a * b
    s_thoi = s_hcn // 2

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (-2.4,1.4);\n'
        '\\coordinate (B) at (2.4,1.4);\n'
        '\\coordinate (C) at (2.4,-1.4);\n'
        '\\coordinate (D) at (-2.4,-1.4);\n'
        '\\coordinate (M) at (0,1.4);\n'
        '\\coordinate (N) at (2.4,0);\n'
        '\\coordinate (P) at (0,-1.4);\n'
        '\\coordinate (Q) at (-2.4,0);\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
        '\\fill[black!14] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=1pt] (M)--(N)--(P)--(Q)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (M)--(P) (Q)--(N);\n'
        '\\fill (O) circle (1.2pt) node[below right] {$O$};\n'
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
        'Cho hình chữ nhật $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Gọi $M, N, P, Q$ lần lượt là trung điểm của bốn cạnh $AB, BC, CD, DA$; hai đoạn $MP$ và $NQ$ cắt nhau tại $O$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, b, tikz)
    )

    l1 = [
        ('\\True Điểm $O$ là tâm đối xứng chung của hình chữ nhật $ABCD$ và hình thoi $MNPQ$',
         'Đúng. Hai đường thẳng $MP, NQ$ cắt nhau tại trung điểm mỗi đường là $O$, đồng thời là giao điểm hai đường chéo của cả hình chữ nhật $ABCD$ và hình thoi $MNPQ$.'),
        ('Hình chữ nhật $ABCD$ và hình thoi $MNPQ$ có tâm đối xứng khác nhau',
         'Sai. Tâm đối xứng của cả hai hình đều trùng tại chính điểm $O$.')
    ]
    l2 = [
        ('\\True Cả hình vẽ gồm $ABCD$ và $MNPQ$ có $2$ trục đối xứng là đường thẳng $MP$ và đường thẳng $NQ$',
         'Đúng. Hai đường thẳng $MP$ và $NQ$ vừa đi qua trung điểm cặp cạnh đối của hình chữ nhật $ABCD$, vừa là hai đường chéo của hình thoi $MNPQ$ nên là $2$ trục đối xứng chung.'),
        ('Đường thẳng chứa đường chéo $AC$ là một trục đối xứng của toàn bộ hình vẽ trên',
         'Sai. Vì $AB = %s\\text{ cm} \\neq BC = %s\\text{ cm}$ nên đường chéo $AC$ không phải là trục đối xứng của hình chữ nhật $ABCD$.' % (a, b))
    ]
    l3 = [
        ('\\True Khi quay hình vẽ một nửa vòng quanh $O$, tam giác $AQM$ chồng khít lên tam giác $CPN$' ,
         'Đúng. Phép quay nửa vòng quanh $O$ biến $A \\to C$, $Q \\to N$ và $M \\to P$, nên tam giác $AQM$ chồng khít lên tam giác $CPN$.'),
        ('Khi quay hình vẽ một nửa vòng quanh $O$, đỉnh $M$ chồng khít lên đỉnh $N$',
         'Sai. Khi quay nửa vòng quanh $O$, trung điểm $M$ của $AB$ phải chồng khít lên trung điểm $P$ của $CD$.')
    ]
    l4 = [
        ('\\True Diện tích hình thoi $MNPQ$ bằng $%s\\text{ cm}^2$, đúng bằng một nửa diện tích hình chữ nhật $ABCD$' % (s_thoi),
         'Đúng. Ta có $MP = %s\\text{ cm}$, $NQ = %s\\text{ cm}$ nên $S_{MNPQ} = \\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$, bằng một nửa $S_{ABCD} = %s\\text{ cm}^2$.' % (b, a, b, a, s_thoi, s_hcn)),
        ('Diện tích hình thoi $MNPQ$ bằng $%s\\text{ cm}^2$' % (s_hcn),
         'Sai. Diện tích hình thoi $MNPQ$ bằng $\\dfrac{1}{2} \\cdot %s \\cdot %s = %s\\text{ cm}^2$.' % (a, b, s_thoi))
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
