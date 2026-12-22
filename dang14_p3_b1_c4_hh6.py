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

def bt_dang14_p3_b1_c4_hh6(self):
    kieu = random.choice(['ngoai', 'trong', 'hai_tgd'])
    if kieu == 'ngoai':
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.2,0);\n'
            '\\coordinate (C) at (2.2,2.2);\n'
            '\\coordinate (D) at (0,2.2);\n'
            '\\coordinate (E) at (4.105,1.1);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (B)--(E)--(C);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        ans = 150
        kq_str = '150'
        noidungcauhoi = ('Cho hình vuông $ABCD$ và tam giác đều $BCE$ chung cạnh $BC$, với điểm $E$ nằm bên ngoài hình vuông như hình vẽ. Số đo của góc $\\widehat{DCE}$ bằng bao nhiêu độ?\n%s' % (tikz))
        loigiai = (
            'Vì $ABCD$ là hình vuông nên $\\widehat{BCD} = 90^\\circ$.\\\\'
            'Vì $BCE$ là tam giác đều nên $\\widehat{BCE} = 60^\\circ$.\\\\'
            'Vì tia $CB$ nằm giữa hai tia $CD$ và $CE$ nên $\\widehat{DCE} = \\widehat{BCD} + \\widehat{BCE} = 90^\\circ + 60^\\circ = 150^\\circ$.\\\\'
            'Vậy đáp án là $150$.'
        )
    elif kieu == 'trong':
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1.1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.4,0);\n'
            '\\coordinate (C) at (2.4,2.4);\n'
            '\\coordinate (D) at (0,2.4);\n'
            '\\coordinate (E) at (1.2,2.078);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (A)--(E)--(B);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        ans = 30
        kq_str = '30'
        noidungcauhoi = ('Cho hình vuông $ABCD$ và tam giác đều $ABE$ chung cạnh $AB$, với điểm $E$ nằm bên trong hình vuông như hình vẽ. Số đo của góc $\\widehat{DAE}$ bằng bao nhiêu độ?\n%s' % (tikz))
        loigiai = (
            'Vì $ABCD$ là hình vuông nên $\\widehat{DAB} = 90^\\circ$.\\\\'
            'Vì $ABE$ là tam giác đều nên $\\widehat{EAB} = 60^\\circ$.\\\\'
            'Vì tia $AE$ nằm giữa hai tia $AD$ và $AB$ nên $\\widehat{DAE} = \\widehat{DAB} - \\widehat{EAB} = 90^\\circ - 60^\\circ = 30^\\circ$.\\\\'
            'Vậy đáp án là $30$.'
        )
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.2,0);\n'
            '\\coordinate (C) at (2.2,2.2);\n'
            '\\coordinate (D) at (0,2.2);\n'
            '\\coordinate (E) at (4.105,1.1);\n'
            '\\coordinate (F) at (1.1,4.105);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (B)--(E)--(C)--(F)--(D);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below left=2pt] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\fill (E) circle (1pt) node[right] {$E$};\n'
            '\\fill (F) circle (1pt) node[above] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        ans = 150
        kq_str = '150'
        noidungcauhoi = ('Vẽ bên ngoài hình vuông $ABCD$ hai tam giác đều $BCE$ và $CDF$ (như hình vẽ). Số đo của góc $\\widehat{ECF}$ tại đỉnh $C$ bằng bao nhiêu độ?\n%s' % (tikz))
        loigiai = (
            'Quanh đỉnh $C$ có tổng các góc là $360^\\circ$, gồm góc $\\widehat{BCD} = 90^\\circ$ (góc hình vuông), $\\widehat{BCE} = 60^\\circ$, $\\widehat{DCF} = 60^\\circ$ (góc tam giác đều) và $\\widehat{ECF}$.\\\\'
            'Do đó $\\widehat{ECF} = 360^\\circ - 90^\\circ - 60^\\circ - 60^\\circ = 150^\\circ$.\\\\'
            'Vậy đáp án là $150$.'
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
