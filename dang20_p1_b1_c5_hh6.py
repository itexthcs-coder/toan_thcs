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

def bt_dang20_p1_b1_c5_hh6(self):
    # Dạng 20: Tính số đo góc dựa vào tính chất chồng khít qua trục đối xứng (TikZ)
    dang = random.choice(['tg_can_goc', 'htc_goc', 'hinh_thoi_goc'])

    if dang == 'tg_can_goc':
        alpha = random.choice([20, 22, 25, 28, 30, 35, 38, 40])
        ans = 2 * alpha
        w_pool = [alpha, 90 - alpha, 180 - alpha, ans + 10, max(10, ans - 10)]
        wrongs = []
        for w in w_pool:
            if w != ans and 0 < w < 180 and w not in wrongs:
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
            'Cho tam giác $ABC$ nhận đường thẳng $d$ đi qua đỉnh $A$ và trung điểm $M$ của cạnh $BC$ làm trục đối xứng (như hình vẽ). Biết $\\widehat{BAM} = %s^\\circ$. Số đo góc $\\widehat{BAC}$ bằng bao nhiêu?\n%s'
            % (alpha, tikz)
        )
        loigiai = (
            'Khi gấp tam giác $ABC$ theo trục đối xứng $d$, nửa bên trái chồng khít lên nửa bên phải nên $\\widehat{CAM} = \\widehat{BAM} = %s^\\circ$.\\\\'
            'Vì tia $AM$ nằm giữa hai tia $AB$ và $AC$ nên $\\widehat{BAC} = \\widehat{BAM} + \\widehat{CAM} = %s^\\circ + %s^\\circ = %s^\\circ$.'
            % (alpha, alpha, alpha, ans)
        )
    elif dang == 'htc_goc':
        alpha = random.choice([50, 55, 60, 65, 70, 72, 75, 80])
        ans = alpha
        w_pool = [180 - alpha, 90 - alpha // 2, 2 * alpha, alpha + 15, alpha - 15]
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
            'Cho hình thang cân $ABCD$ ($AB // CD$) có trục đối xứng $d$ đi qua trung điểm $M$ của $AB$ và trung điểm $N$ của $CD$. Biết $\\widehat{ADC} = %s^\\circ$. Số đo góc $\\widehat{BCD}$ là:\n%s'
            % (alpha, tikz)
        )
        loigiai = (
            'Khi gấp hình thang cân $ABCD$ theo trục đối xứng $d$, cạnh bên $AD$ chồng khít lên cạnh bên $BC$ và đỉnh $D$ trùng khít lên đỉnh $C$.\\\\'
            'Do đó hai góc ở đáy lớn bằng nhau: $\\widehat{BCD} = \\widehat{ADC} = %s^\\circ$.'
            % (alpha)
        )
    else:
        alpha = random.choice([25, 30, 35, 40, 50, 55, 60])
        ans = 2 * alpha
        w_pool = [alpha, 180 - 2 * alpha, 90 - alpha, ans + 20, max(10, ans - 20)]
        wrongs = []
        for w in w_pool:
            if w != ans and 0 < w < 180 and w not in wrongs:
                wrongs.append(w)
            if len(wrongs) == 3:
                break
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,1.5);\n'
            '\\coordinate (B) at (2.4,2.8);\n'
            '\\coordinate (C) at (4.8,1.5);\n'
            '\\coordinate (D) at (2.4,0.2);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt, dashed] (-0.5,1.5)--(5.3,1.5) node[right] {$d$};\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        noidungcauhoi = (
            'Cho hình thoi $ABCD$ nhận đường thẳng $d$ chứa đường chéo $AC$ làm trục đối xứng (như hình vẽ). Biết $\\widehat{BAC} = %s^\\circ$. Số đo góc $\\widehat{BAD}$ bằng:\n%s'
            % (alpha, tikz)
        )
        loigiai = (
            'Khi gấp hình thoi $ABCD$ theo trục đối xứng $AC$, cạnh $AB$ chồng khít lên cạnh $AD$ nên $\\widehat{DAC} = \\widehat{BAC} = %s^\\circ$.\\\\'
            'Vậy $\\widehat{BAD} = \\widehat{BAC} + \\widehat{DAC} = %s^\\circ + %s^\\circ = %s^\\circ$.'
            % (alpha, alpha, alpha, ans)
        )

    da = '$%s^\\circ$' % (ans)
    das1 = '$%s^\\circ$' % (wrongs[0])
    das2 = '$%s^\\circ$' % (wrongs[1])
    das3 = '$%s^\\circ$' % (wrongs[2])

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
