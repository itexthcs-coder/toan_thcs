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

def bt_dang18_p1_b2_c5_hh6(self):
    # Dạng 18: Tính số đo góc dựa vào tính chất chồng khít khi quay nửa vòng quanh tâm đối xứng O (TikZ)
    dang = random.choice(['hbh_doi', 'hbh_goc_cheo', 'thoi_doi'])

    if dang == 'hbh_doi':
        alpha = random.choice([55, 60, 65, 70, 75, 110, 120, 125])
        ans = alpha
        w_pool = [180 - alpha, 90, alpha + 15, abs(alpha - 20)]
        wrongs = []
        for w in w_pool:
            if w != ans and 0 < w < 180 and w not in wrongs:
                wrongs.append(w)
            if len(wrongs) == 3:
                break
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
            'Cho hình bình hành $ABCD$ có tâm đối xứng $O$ (như hình vẽ). Biết góc $\\widehat{DAB} = %s^\\circ$. Số đo góc $\\widehat{BCD}$ bằng bao nhiêu?\n%s'
            % (alpha, tikz)
        )
        loigiai = (
            'Khi quay hình bình hành $ABCD$ một nửa vòng quanh tâm đối xứng $O$, đỉnh $A$ trùng khít đỉnh $C$, cạnh $AB$ trùng $CD$ và cạnh $AD$ trùng $CB$.\\\\'
            'Do đó hai góc $\\widehat{DAB}$ và $\\widehat{BCD}$ chồng khít lên nhau nên $\\widehat{BCD} = \\widehat{DAB} = %s^\\circ$.'
            % (alpha)
        )
    elif dang == 'hbh_goc_cheo':
        alpha = random.choice([25, 28, 32, 35, 40, 42])
        ans = alpha
        w_pool = [90 - alpha, 2 * alpha, 180 - alpha, alpha + 10]
        wrongs = [w for w in w_pool if w != ans][:3]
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
            'Cho hình bình hành $ABCD$ có tâm đối xứng $O$ là giao điểm hai đường chéo (như hình vẽ). Biết $\\widehat{OAB} = %s^\\circ$. Số đo góc $\\widehat{OCD}$ là:\n%s'
            % (alpha, tikz)
        )
        loigiai = (
            'Khi quay hình bình hành một nửa vòng quanh tâm đối xứng $O$, đoạn $OA$ chồng khít lên $OC$ và cạnh $AB$ chồng khít lên $CD$.\\\\'
            'Vậy góc $\\widehat{OAB}$ chồng khít lên góc $\\widehat{OCD}$, suy ra $\\widehat{OCD} = \\widehat{OAB} = %s^\\circ$.'
            % (alpha)
        )
    else:
        alpha = random.choice([50, 60, 70, 80, 100, 110])
        ans = alpha
        w_pool = [180 - alpha, alpha // 2, 90, alpha + 20]
        wrongs = []
        for w in w_pool:
            if w != ans and 0 < w < 180 and w not in wrongs:
                wrongs.append(w)
            if len(wrongs) == 3:
                break
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (-2.2,0);\n'
            '\\coordinate (B) at (0,1.4);\n'
            '\\coordinate (C) at (2.2,0);\n'
            '\\coordinate (D) at (0,-1.4);\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=0.8pt, dashed] (A)--(C) (B)--(D);\n'
            '\\fill (O) circle (1.2pt) node[below right] {$O$};\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình thoi $ABCD$ nhận giao điểm $O$ của hai đường chéo làm tâm đối xứng (như hình vẽ). Biết $\\widehat{ABC} = %s^\\circ$. Số đo góc $\\widehat{ADC}$ bằng:\n%s'
            % (alpha, tikz)
        )
        loigiai = (
            'Khi quay hình thoi $ABCD$ một nửa vòng quanh tâm đối xứng $O$, góc $\\widehat{ABC}$ chồng khít lên góc $\\widehat{ADC}$ nên $\\widehat{ADC} = \\widehat{ABC} = %s^\\circ$.'
            % (alpha)
        )

    da = '$%s^\\circ$' % (ans)
    das1, das2, das3 = '$%s^\\circ$' % (wrongs[0]), '$%s^\\circ$' % (wrongs[1]), '$%s^\\circ$' % (wrongs[2])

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
