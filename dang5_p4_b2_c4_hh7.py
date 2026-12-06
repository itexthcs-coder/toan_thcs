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

def bt_dang5_p4_b2_c4_hh7(self):
    # Dạng 5: Cộng/trừ đoạn thẳng để tạo cặp cạnh bằng nhau cho trường hợp c.c.c
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_val = random.choice([2, 3, 4])
        bc_val = random.choice([2, 3, 4])
        ac_val = ab_val + bc_val
        ae_val = random.choice([4, 5, 6])
        ce_val = random.choice([5, 6, 7])
        goc_e = random.choice([65, 70, 75, 80])

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (1.5,0);\n'
            '\\coordinate (C) at (4.5,0);\n'
            '\\coordinate (D) at (6,0);\n'
            '\\coordinate (E) at (2.2,2.2);\n'
            '\\coordinate (F) at (3.8,-2.2);\n'
            '\\draw[line width=1pt] (A)--(D) (A)--(E)--(C) (D)--(F)--(B);\n'
            '\\fill (A) circle (1pt) node[left] {$A$};\n'
            '\\fill (B) circle (1pt) node[above] {$B$};\n'
            '\\fill (C) circle (1pt) node[below] {$C$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\fill (E) circle (1pt) node[above] {$E$};\n'
            '\\fill (F) circle (1pt) node[below] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho đoạn thẳng $AD$, lấy hai điểm $B$ và $C$ nằm giữa $A$ và $D$ sao cho $AB = CD = %s\\text{ cm}$ và $BC = %s\\text{ cm}$. Lấy hai điểm $E$ và $F$ nằm khác phía đối với đường thẳng $AD$ sao cho $AE = DF = %s\\text{ cm}$ và $CE = BF = %s\\text{ cm}$. Biết $\\widehat{AEC} = %s^\\circ$.\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng $AC = DB$.
            \\item Chứng minh rằng $\\Delta AEC = \\Delta DFB$.
            \\item Tính số đo góc $\\widehat{DFB}$ và chứng minh $AE // DF$.
            \\end{enumEX}'''
            % (ab_val, bc_val, ae_val, ce_val, goc_e, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì điểm $B$ nằm giữa $A$ và $C$ nên:\\*
            $AC = AB + BC = %s + %s = %s\\text{ cm}$.\\*
            Vì điểm $C$ nằm giữa $B$ và $D$ nên:\\*
            $DB = DC + BC = %s + %s = %s\\text{ cm}$.\\*
            Vậy $AC = DB = %s\\text{ cm}$.
            \\item Xét $\\Delta AEC$ và $\\Delta DFB$ có:\\*
            $AE = DF = %s\\text{ cm}$ (giả thiết);\\*
            $CE = BF = %s\\text{ cm}$ (giả thiết);\\*
            $AC = DB = %s\\text{ cm}$ (chứng minh ở câu a).\\*
            Vậy $\\Delta AEC = \\Delta DFB$ (c.c.c).
            \\item Từ $\\Delta AEC = \\Delta DFB$ (chứng minh ở câu b) suy ra các cặp góc tương ứng bằng nhau:\\*
            - $\\widehat{DFB} = \\widehat{AEC} = %s^\\circ$.\\*
            - $\\widehat{EAC} = \\widehat{FDB}$, hay $\\widehat{EAD} = \\widehat{FDA}$.\\*
            Hai góc $\\widehat{EAD}$ và $\\widehat{FDA}$ ở vị trí so le trong và bằng nhau nên $AE // DF$.
            \\end{enumEX}'''
            % (ab_val, bc_val, ac_val, ab_val, bc_val, ac_val, ac_val, ae_val, ce_val, ac_val, goc_e)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
