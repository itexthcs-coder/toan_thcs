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

def bt_dang17_p1_b2_c5_hh6(self):
    # Dạng 17: Tính độ dài đoạn thẳng hoặc chu vi dựa vào tính chồng khít quanh tâm đối xứng O (TikZ)
    dang = random.choice(['hbh_duong_cheo', 'hbh_chu_vi', 'lg_deu_cheo'])

    if dang == 'hbh_duong_cheo':
        oa = random.choice([3, 4, 5, 6])
        ob = random.choice([2, 4, 5, 7])
        while ob == oa:
            ob = random.choice([2, 4, 5, 7])
        ans = 2 * oa + 2 * ob
        wrongs = [oa + ob, 2 * oa + ob, ans + 4]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\coordinate (B) at (4.6,2.0);\n'
            '\\coordinate (A) at (1.0,2.0);\n'
            '\\coordinate (O) at (2.3,1.0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
            '\\fill (O) circle (1.2pt) node[above] {$O$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình bình hành $ABCD$ có tâm đối xứng là giao điểm $O$ của hai đường chéo (như hình vẽ). Biết $OA = %s\\text{ cm}$ và $OB = %s\\text{ cm}$. Tổng độ dài hai đường chéo $AC + BD$ bằng bao nhiêu?\n%s'
            % (oa, ob, tikz)
        )
        loigiai = (
            'Khi quay hình bình hành $ABCD$ một nửa vòng quanh tâm đối xứng $O$, đoạn $OA$ chồng khít lên $OC$ và đoạn $OB$ chồng khít lên $OD$.\\\\'
            'Suy ra $OC = OA = %s\\text{ cm} \\Rightarrow AC = 2 \\cdot %s = %s\\text{ cm}$ và $OD = OB = %s\\text{ cm} \\Rightarrow BD = 2 \\cdot %s = %s\\text{ cm}$.\\\\'
            'Vậy $AC + BD = %s + %s = %s\\text{ cm}$.'
            % (oa, oa, 2 * oa, ob, ob, 2 * ob, 2 * oa, 2 * ob, ans)
        )
    elif dang == 'hbh_chu_vi':
        ab = random.choice([5, 6, 7, 8, 9])
        bc = random.choice([3, 4, 5, 6])
        while bc >= ab:
            bc = 4
        ans = 2 * (ab + bc)
        wrongs = [ab + bc, 2 * ab + bc, ans + 2]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (3.6,0);\n'
            '\\coordinate (B) at (4.6,2.0);\n'
            '\\coordinate (A) at (1.0,2.0);\n'
            '\\coordinate (O) at (2.3,1.0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
            '\\fill (O) circle (1.2pt) node[above] {$O$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình bình hành $ABCD$ có tâm đối xứng $O$, biết $AB = %s\\text{ cm}$ và $BC = %s\\text{ cm}$ (như hình vẽ). Chu vi hình bình hành $ABCD$ bằng bao nhiêu?\n%s'
            % (ab, bc, tikz)
        )
        loigiai = (
            'Khi quay hình bình hành $ABCD$ một nửa vòng quanh tâm đối xứng $O$, cạnh $AB$ chồng khít lên $CD$ và cạnh $BC$ chồng khít lên $DA$.\\\\'
            'Do đó $CD = AB = %s\\text{ cm}$ và $DA = BC = %s\\text{ cm}$.\\\\'
            'Chu vi hình bình hành $ABCD$ là: $2 \\cdot (%s + %s) = %s\\text{ cm}$.'
            % (ab, bc, ab, bc, ans)
        )
    else:
        oa = random.choice([3, 4, 5, 6, 7])
        ans = 2 * oa
        wrongs = [oa, 3 * oa, 6 * oa]
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (120:1.6);\n'
            '\\coordinate (B) at (60:1.6);\n'
            '\\coordinate (C) at (0:1.6);\n'
            '\\coordinate (D) at (-60:1.6);\n'
            '\\coordinate (E) at (-120:1.6);\n'
            '\\coordinate (F) at (180:1.6);\n'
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
            'Cho hình lục giác đều $ABCDEF$ có tâm đối xứng $O$ là giao điểm ba đường chéo chính (như hình vẽ). Biết $OA = %s\\text{ cm}$. Độ dài đường chéo chính $BE$ bằng bao nhiêu?\n%s'
            % (oa, tikz)
        )
        loigiai = (
            'Khi quay lục giác đều quanh tâm đối xứng $O$ một nửa vòng, đỉnh $A$ trùng khít đỉnh $D$ nên $OD = OA = %s\\text{ cm}$.\\\\'
            'Do đó đường chéo chính $AD = 2 \\cdot %s = %s\\text{ cm}$. Vì ba đường chéo chính của lục giác đều bằng nhau nên $BE = AD = %s\\text{ cm}$.'
            % (oa, oa, ans, ans)
        )

    da = '$%s\\text{ cm}$' % (ans)
    das1 = '$%s\\text{ cm}$' % (wrongs[0])
    das2 = '$%s\\text{ cm}$' % (wrongs[1])
    das3 = '$%s\\text{ cm}$' % (wrongs[2])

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
