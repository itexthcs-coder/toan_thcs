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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang13_p4_b3_c4_hh7(self):
    # Dạng 13: Khai thác tia phân giác và tia đối
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ang_xOy = random.choice([50, 60, 70, 80])
        half_xOy = ang_xOy // 2
        ang_ACO = random.choice([110, 115, 120, 125, 130])
        ang_ACD = 180 - ang_ACO
        len_OA = random.randint(5, 11)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (x) at (4.2,2.2);\n"
            "\\coordinate (y) at (4.2,-2.2);\n"
            "\\coordinate (A) at ($(O)!0.75!(x)$);\n"
            "\\coordinate (B) at ($(O)!0.75!(y)$);\n"
            "\\coordinate (C) at (2.0,0);\n"
            "\\coordinate (D) at (4.5,0);\n"
            "\\draw[line width=1pt] (O)--(x) (O)--(y) (O)--(D) (A)--(C)--(B);\n"
            "\\fill (O) circle (1pt) node[left] {$O$};\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (C) circle (1pt) node[above left] {$C$};\n"
            "\\fill (D) circle (1pt) node[right] {$D$};\n"
            "\\node[above] at (x) {$x$};\n"
            "\\node[below] at (y) {$y$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho góc $\\widehat{xOy} = %s^\\circ$. Trên tia $Ox$ lấy điểm $A$, trên tia $Oy$ lấy điểm $B$ sao cho $OA = OB = %s\\text{ cm}$. Lấy điểm $C$ nằm trong góc $\\widehat{xOy}$ sao cho $\\widehat{COA} = \\widehat{COB}$ và $\\widehat{ACO} = %s^\\circ$. Trên tia đối của tia $CO$ lấy điểm $D$. \\\\*
            a) Chứng minh rằng $\\Delta OAC = \\Delta OBC$. \\\\*
            b) Tính số đo $\\widehat{ACD}$ và chứng minh $\\widehat{ACD} = \\widehat{BCD}$.
            %s'''
            % (ang_xOy, len_OA, ang_ACO, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì điểm $C$ nằm trong $\\widehat{xOy} = %s^\\circ$ và $\\widehat{COA} = \\widehat{COB}$ nên $OC$ là tia phân giác của $\\widehat{xOy}$, suy ra $\\widehat{COA} = \\widehat{COB} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\*
            Xét $\\Delta OAC$ và $\\Delta OBC$ có:\\\\*
            $OA = OB = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{COA} = \\widehat{COB} = %s^\\circ$ (chứng minh trên);\\\\*
            $OC$ là cạnh chung.\\\\*
            Vậy $\\Delta OAC = \\Delta OBC$ (c.g.c).
            \\item Vì tia $CD$ và tia $CO$ là hai tia đối nhau nên $\\widehat{ACO} + \\widehat{ACD} = 180^\\circ$ (hai góc kề bù).\\\\*
            Suy ra $\\widehat{ACD} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*
            Từ $\\Delta OAC = \\Delta OBC$ suy ra $\\widehat{BCO} = \\widehat{ACO} = %s^\\circ$ (hai góc tương ứng).\\\\*
            Tương tự, $\\widehat{BCD} = 180^\\circ - \\widehat{BCO} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*
            Vậy $\\widehat{ACD} = \\widehat{BCD} = %s^\\circ$.
            \\end{enumEX}'''
            % (ang_xOy, ang_xOy, half_xOy, len_OA, half_xOy, ang_ACO, ang_ACD, ang_ACO, ang_ACO, ang_ACD, ang_ACD)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
