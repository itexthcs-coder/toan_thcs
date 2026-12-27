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

def bt_dang2_p2_b2_c5_hh6(self):
    # Dạng 2: Phân tích hình lục giác đều ghép bởi hai hình thang cân qua tâm đối xứng O (TikZ)
    a = random.choice([3, 4, 5, 6, 7])
    cv_htc = 5 * a
    tong_3_cheo = 6 * a

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\coordinate (A) at (120:1.7);\n'
        '\\coordinate (B) at (60:1.7);\n'
        '\\coordinate (C) at (0:1.7);\n'
        '\\coordinate (D) at (-60:1.7);\n'
        '\\coordinate (E) at (-120:1.7);\n'
        '\\coordinate (F) at (180:1.7);\n'
        '\\draw[line width=1pt] (A)--(B)--(C)--(D)--(E)--(F)--cycle;\n'
        '\\draw[line width=0.8pt, dashed] (A)--(D) (B)--(E) (C)--(F);\n'
        '\\fill (O) circle (1.2pt) node[below] {$O$};\n'
        '\\fill (A) circle (1pt) node[above left] {$A$};\n'
        '\\fill (B) circle (1pt) node[above right] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\fill (D) circle (1pt) node[below right] {$D$};\n'
        '\\fill (E) circle (1pt) node[below left] {$E$};\n'
        '\\fill (F) circle (1pt) node[left] {$F$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    noidungcauhoi = (
        'Cho hình lục giác đều $ABCDEF$ cạnh $%s\\text{ cm}$ có tâm đối xứng $O$ là giao điểm ba đường chéo chính $AD, BE, CF$ (như hình vẽ). Xét tính đúng, sai của các khẳng định sau:\n%s'
        % (a, tikz)
    )

    l1 = [
        ('\\True Khi quay hình lục giác đều một nửa vòng quanh $O$, hình thang cân $ABCD$ chồng khít lên hình thang cân $DEFA$',
         'Đúng. Phép quay nửa vòng quanh $O$ biến $A \\to D$, $B \\to E$, $C \\to F$, $D \\to A$, nên hình thang cân $ABCD$ chồng khít lên hình thang cân $DEFA$.'),
        ('Mỗi hình thang cân $ABCD$ riêng lẻ cũng nhận điểm $O$ làm tâm đối xứng',
         'Sai. Điểm $O$ nằm ngay trên đáy lớn $AD$ của hình thang cân $ABCD$, nên khi quay nửa vòng quanh $O$, $ABCD$ không chồng khít lên chính nó.')
    ]
    l2 = [
        ('\\True Đường chéo phụ $AC$ không đi qua tâm đối xứng $O$',
         'Đúng. Chỉ có ba đường chéo chính $AD, BE, CF$ đi qua tâm đối xứng $O$; các đường chéo phụ như $AC$ không đi qua $O$.'),
        ('Giao điểm của hai đường chéo phụ $AC$ và $BD$ là tâm đối xứng của hình lục giác đều $ABCDEF$',
         'Sai. Tâm đối xứng $O$ là giao điểm của ba đường chéo chính $AD, BE, CF$, không phải giao điểm của $AC$ và $BD$.')
    ]
    l3 = [
        ('\\True Tổng độ dài ba đường chéo chính $AD + BE + CF$ bằng $%s\\text{ cm}$, đúng bằng chu vi hình lục giác đều $ABCDEF$' % (tong_3_cheo),
         'Đúng. Mỗi đường chéo chính dài $2 \\cdot %s = %s\\text{ cm}$ nên $AD + BE + CF = 3 \\cdot %s = %s\\text{ cm}$, bằng đúng chu vi $6 \\cdot %s = %s\\text{ cm}$.' % (a, 2 * a, 2 * a, tong_3_cheo, a, tong_3_cheo)),
        ('Tổng độ dài ba đường chéo chính $AD + BE + CF$ bằng $%s\\text{ cm}$' % (3 * a),
         'Sai. Độ dài mỗi đường chéo chính gấp đôi cạnh, tức bằng $2 \\cdot %s = %s\\text{ cm}$, nên tổng ba đường chéo chính là $3 \\cdot %s = %s\\text{ cm}$.' % (a, 2 * a, 2 * a, tong_3_cheo))
    ]
    l4 = [
        ('\\True Chu vi của hình thang cân $ABCD$ bằng $%s\\text{ cm}$' % (cv_htc),
         'Đúng. Hình thang cân $ABCD$ có ba cạnh $AB = BC = CD = %s\\text{ cm}$ và đáy lớn $AD = 2 \\cdot %s = %s\\text{ cm}$ nên chu vi là $3 \\cdot %s + %s = %s\\text{ cm}$.' % (a, a, 2 * a, a, 2 * a, cv_htc)),
        ('Hình lục giác đều $ABCDEF$ có $6$ tâm đối xứng',
         'Sai. Hình lục giác đều có $6$ trục đối xứng nhưng chỉ có duy nhất $1$ tâm đối xứng là giao điểm $O$.')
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
