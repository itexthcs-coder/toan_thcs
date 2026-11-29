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
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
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
from mpl_toolkits.mplot3d import Axes3D


def bt_dang8_p4_b5_c9_hh8(self):
    # Dạng 8: Hệ thức tích độ dài trong hình bình hành
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        pairs = [(4, 5, 6), (2, 6, 4), (3, 9, 6), (4, 12, 8)]
        ef, fg, ae = random.choice(pairs)
        eg = ef + fg

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (D) at (0,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (A) at (1.5,3);\n'
            '\\coordinate (B) at (5.5,3);\n'
            '\\coordinate (G) at (7,0);\n'
            '\\coordinate (E) at (intersection of A--G and B--D);\n'
            '\\coordinate (F) at (intersection of A--G and B--C);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;\n'
            '\\draw[line width=1pt] (B)--(D) (A)--(G) (C)--(G);\n'
            '\\fill (A) circle (1pt) node[above left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above right] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[below left] {$D$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$};\n'
            '\\fill (G) circle (1pt) node[below right] {$G$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho hình bình hành $ABCD$. Qua đỉnh $A$ vẽ một đường thẳng cắt đường chéo $BD$ tại $E$, '
            'cắt cạnh $BC$ tại $F$ và cắt tia $DC$ tại $G$. Biết $EF = %s\\text{ cm}$ và $FG = %s\\text{ cm}$.\\\n'
            'a) Chứng minh $\\Delta ADE \\backsim \\Delta FBE$ và $\\Delta ABE \\backsim \\Delta GDE$.\\\n'
            'b) Chứng minh $AE^2 = EF \\cdot EG$ và tính độ dài đoạn thẳng $AE$.\n%s'
            % (ef, fg, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $ABCD$ là hình bình hành nên $AD // BC$ và $AB // DC$.\\\n'
            'Xét $\\Delta ADE$ và $\\Delta FBE$ có: $AD // BF$ nên $\\widehat{DAE} = \\widehat{BFE}$ (so le trong) và $\\widehat{ADE} = \\widehat{FBE}$ (so le trong).\\\n'
            'Vậy $\\Delta ADE \\backsim \\Delta FBE$ (góc - góc).\\\n'
            'Tương tự, vì $AB // DG$ nên $\\widehat{BAE} = \\widehat{DGE}$ (so le trong) và $\\widehat{ABE} = \\widehat{GDE}$ (so le trong).\\\n'
            'Vậy $\\Delta ABE \\backsim \\Delta GDE$ (góc - góc).\n'
            '\\item Từ $\\Delta ADE \\backsim \\Delta FBE$ suy ra $\\frac{AE}{EF} = \\frac{DE}{BE}$ (1).\\\n'
            'Từ $\\Delta ABE \\backsim \\Delta GDE$ suy ra $\\frac{EG}{AE} = \\frac{DE}{BE}$ (2).\\\n'
            'Từ (1) và (2) ta có $\\frac{AE}{EF} = \\frac{EG}{AE} \\Rightarrow AE^2 = EF \\cdot EG$.\\\n'
            'Ta có $EG = EF + FG = %s + %s = %s\\text{ cm}$.\\\n'
            'Thay số vào hệ thức trên: $AE^2 = %s \\cdot %s = %s \\Rightarrow AE = %s\\text{ cm}$.\n'
            '\\end{enumEX}'
            % (ef, fg, eg, ef, eg, ef * eg, ae)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
