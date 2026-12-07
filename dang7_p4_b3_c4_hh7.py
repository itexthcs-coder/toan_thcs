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

def bt_dang7_p4_b3_c4_hh7(self):
    # Dạng 7: Chứng minh ba điểm thẳng hàng qua tổng góc
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_AB = random.choice([6, 8, 10, 12])
        len_OA = len_AB // 2
        len_AC = random.randint(3, 8)
        len_OC = random.randint(5, 11)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (-2.2,0);\n"
            "\\coordinate (B) at (2.2,0);\n"
            "\\coordinate (O) at (0,0);\n"
            "\\coordinate (x) at (-2.2,2.4);\n"
            "\\coordinate (y) at (2.2,-2.4);\n"
            "\\coordinate (C) at (-2.2,1.8);\n"
            "\\coordinate (D) at (2.2,-1.8);\n"
            "\\draw[line width=1pt] (A)--(B) (A)--(x) (B)--(y) (C)--(D);\n"
            "\\fill (A) circle (1pt) node[below left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above right] {$B$};\n"
            "\\fill (O) circle (1pt) node[above right] {$O$};\n"
            "\\fill (C) circle (1pt) node[left] {$C$};\n"
            "\\fill (D) circle (1pt) node[right] {$D$};\n"
            "\\node[above] at (x) {$x$};\n"
            "\\node[below] at (y) {$y$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho đoạn thẳng $AB = %s\\text{ cm}$ có trung điểm $O$. Trên hai nửa mặt phẳng đối nhau bờ $AB$, vẽ hai tia $Ax$ và $By$ cùng vuông góc với $AB$. Trên tia $Ax$ lấy điểm $C$, trên tia $By$ lấy điểm $D$ sao cho $AC = BD = %s\\text{ cm}$. \\\\*
            a) Chứng minh rằng $\\Delta OAC = \\Delta OBD$. \\\\*
            b) Chứng minh ba điểm $C, O, D$ thẳng hàng và tính độ dài đoạn thẳng $CD$ biết $OC = %s\\text{ cm}$.
            %s'''
            % (len_AB, len_AC, len_OC, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $O$ là trung điểm của đoạn thẳng $AB = %s\\text{ cm}$ nên $OA = OB = \\dfrac{%s}{2} = %s\\text{ cm}$.\\\\*
            Vì $Ax \\perp AB$ và $By \\perp AB$ nên $\\widehat{OAC} = \\widehat{OBD} = 90^\\circ$.\\\\*
            Xét $\\Delta OAC$ và $\\Delta OBD$ có:\\\\*
            $OA = OB = %s\\text{ cm}$ (chứng minh trên);\\\\*
            $\\widehat{OAC} = \\widehat{OBD} = 90^\\circ$ (chứng minh trên);\\\\*
            $AC = BD = %s\\text{ cm}$ (theo giả thiết).\\\\*
            Vậy $\\Delta OAC = \\Delta OBD$ (c.g.c).
            \\item Từ $\\Delta OAC = \\Delta OBD$ suy ra $\\widehat{AOC} = \\widehat{BOD}$ (hai góc tương ứng) và $OD = OC = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\*
            Vì $C$ và $D$ nằm trên hai nửa mặt phẳng đối nhau bờ $AB$ nên tia $OB$ nằm giữa hai tia $OC$ và $OD$, mặt khác $A, O, B$ thẳng hàng nên:\\\\*
            $\\widehat{AOC} + \\widehat{BOC} = 180^\\circ$ (hai góc kề bù).\\\\*
            Thay $\\widehat{AOC} = \\widehat{BOD}$ ta được $\\widehat{BOD} + \\widehat{BOC} = 180^\\circ \\Rightarrow \\widehat{COD} = 180^\\circ$.\\\\*
            Vậy ba điểm $C, O, D$ thẳng hàng (với $O$ nằm giữa $C$ và $D$).\\\\*
            Do đó $CD = OC + OD = %s + %s = %s\\text{ cm}$.
            \\end{enumEX}'''
            % (len_AB, len_AB, len_OA, len_OA, len_AC, len_OC, len_OC, len_OC, 2 * len_OC)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
