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

def bt_dang6_p4_b3_c4_hh7(self):
    # Dạng 6: Khai thác góc kề bù và bắc cầu hai tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ang_B = random.choice([55, 60, 65, 70])
        ang_ABD = 180 - ang_B
        len_AB = random.randint(5, 10)
        len_BD = random.randint(3, 6)
        len_AD = random.randint(7, 13)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2.5);\n"
            "\\coordinate (B) at (-1.5,0);\n"
            "\\coordinate (C) at (1.5,0);\n"
            "\\coordinate (D) at (-3.2,0);\n"
            "\\coordinate (E) at (3.2,0);\n"
            "\\coordinate (H) at (-2.1,1.3);\n"
            "\\coordinate (K) at (2.1,1.3);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (D)--(E) (A)--(D) (A)--(E) (B)--(H) (C)--(K);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (E) circle (1pt) node[below] {$E$};\n"
            "\\fill (H) circle (1pt) node[above left] {$H$};\n"
            "\\fill (K) circle (1pt) node[above right] {$K$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ có $AB = AC = %s\\text{ cm}$ và $\\widehat{ABC} = \\widehat{ACB} = %s^\\circ$. Trên tia đối của tia $BC$ lấy điểm $D$, trên tia đối của tia $CB$ lấy điểm $E$ sao cho $BD = CE = %s\\text{ cm}$. \\\\*
            a) Tính số đo $\\widehat{ABD}$ và chứng minh rằng $\\Delta ABD = \\Delta ACE$. \\\\*
            b) Kẻ $BH \\perp AD$ ($H \\in AD$) và $CK \\perp AE$ ($K \\in AE$). Chứng minh $BH = CK$ và tính độ dài $AE$ biết $AD = %s\\text{ cm}$.
            %s'''
            % (len_AB, ang_B, len_BD, len_AD, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì tia $BD$ và tia $BC$ là hai tia đối nhau nên $\\widehat{ABD} + \\widehat{ABC} = 180^\\circ$ (hai góc kề bù).\\\\*
            Suy ra $\\widehat{ABD} = 180^\\circ - %s^\\circ = %s^\\circ$.\\\\*
            Tương tự, $\\widehat{ACE} = 180^\\circ - \\widehat{ACB} = 180^\\circ - %s^\\circ = %s^\\circ$. Do đó $\\widehat{ABD} = \\widehat{ACE}$.\\\\*
            Xét $\\Delta ABD$ và $\\Delta ACE$ có:\\\\*
            $AB = AC = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{ABD} = \\widehat{ACE} = %s^\\circ$ (chứng minh trên);\\\\*
            $BD = CE = %s\\text{ cm}$ (theo giả thiết).\\\\*
            Vậy $\\Delta ABD = \\Delta ACE$ (c.g.c).
            \\item Từ $\\Delta ABD = \\Delta ACE$ suy ra $AE = AD = %s\\text{ cm}$ (hai cạnh tương ứng) và $\\widehat{ADB} = \\widehat{AEC}$ (hai góc tương ứng).\\\\*
            Xét $\\Delta BHD$ và $\\Delta CKE$ có:\\\\*
            $\\widehat{BHD} = \\widehat{CKE} = 90^\\circ$ ($BH \\perp AD, CK \\perp AE$);\\\\*
            $\\widehat{HBD} = 90^\\circ - \\widehat{ADB} = 90^\\circ - \\widehat{AEC} = \\widehat{KCE}$;\\\\*
            $BD = CE = %s\\text{ cm}$ (theo giả thiết).\\\\*
            Vậy $\\Delta BHD = \\Delta CKE$ (g.c.g). Suy ra $BH = CK$ (hai cạnh tương ứng).
            \\end{enumEX}'''
            % (ang_B, ang_ABD, ang_B, ang_ABD, len_AB, ang_ABD, len_BD, len_AD, len_BD)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
