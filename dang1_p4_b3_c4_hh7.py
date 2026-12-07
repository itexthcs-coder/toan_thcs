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

def bt_dang1_p4_b3_c4_hh7(self):
    # Dạng 1: Khai thác trung điểm và góc đối đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ang_A = random.choice([35, 40, 45, 50, 55, 60, 65])
        ang_O = random.choice([50, 55, 60, 65, 70, 75, 80])
        ang_C = 180 - ang_A - ang_O
        len_OA = random.randint(4, 12)
        len_AC = random.randint(5, 14)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (A) at (-2.4,0.8);\n"
            "\\coordinate (B) at (2.4,-0.8);\n"
            "\\coordinate (C) at (-1.2,-1.6);\n"
            "\\coordinate (D) at (1.2,1.6);\n"
            "\\draw[line width=1pt] (A)--(B) (C)--(D) (A)--(C) (B)--(D);\n"
            "\\draw[line width=1pt, dashed] (A)--(D) (B)--(C);\n"
            "\\fill (O) circle (1pt) node[above left] {$O$};\n"
            "\\fill (A) circle (1pt) node[left] {$A$};\n"
            "\\fill (B) circle (1pt) node[right] {$B$};\n"
            "\\fill (C) circle (1pt) node[below] {$C$};\n"
            "\\fill (D) circle (1pt) node[above] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho đoạn thẳng $AB$ có $O$ là trung điểm và $OA = %s\\text{ cm}$. Qua $O$ vẽ một đường thẳng $d$ bất kì không trùng với $AB$. Trên đường thẳng $d$, lấy hai điểm $C$ và $D$ sao cho $O$ nằm giữa $C$ và $D$, đồng thời $\\widehat{OAC} = \\widehat{OBD} = %s^\\circ$, $\\widehat{AOC} = %s^\\circ$ và $AC = %s\\text{ cm}$. \\\\*
            a) Chứng minh rằng $\\Delta OAC = \\Delta OBD$. \\\\*
            b) Chứng minh $AC // BD$ và tính độ dài đoạn thẳng $BD$, số đo $\\widehat{ODB}$.
            %s'''
            % (len_OA, ang_A, ang_O, len_AC, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $O$ là trung điểm của đoạn thẳng $AB$ nên $OA = OB = %s\\text{ cm}$.\\\\*
            Xét $\\Delta OAC$ và $\\Delta OBD$ có:\\\\*
            $\\widehat{OAC} = \\widehat{OBD} = %s^\\circ$ (theo giả thiết);\\\\*
            $OA = OB$ (chứng minh trên);\\\\*
            $\\widehat{AOC} = \\widehat{BOD}$ (hai góc đối đỉnh).\\\\*
            Vậy $\\Delta OAC = \\Delta OBD$ (g.c.g).
            \\item Từ $\\Delta OAC = \\Delta OBD$ (chứng minh ở câu a), suy ra:\\\\*
            - $\\widehat{OAC} = \\widehat{OBD}$ (hai góc tương ứng). Mà hai góc này ở vị trí so le trong nên $AC // BD$.\\\\*
            - $BD = AC = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\*
            Xét $\\Delta OAC$, theo định lí tổng ba góc của một tam giác ta có:\\\\*
            $\\widehat{OCA} = 180^\\circ - (\\widehat{OAC} + \\widehat{AOC}) = 180^\\circ - (%s^\\circ + %s^\\circ) = %s^\\circ$.\\\\*
            Suy ra $\\widehat{ODB} = \\widehat{OCA} = %s^\\circ$ (hai góc tương ứng của hai tam giác bằng nhau).
            \\end{enumEX}'''
            % (len_OA, ang_A, len_AC, ang_A, ang_O, ang_C, ang_C)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
