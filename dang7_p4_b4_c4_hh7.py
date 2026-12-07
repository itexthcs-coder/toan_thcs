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

def bt_dang7_p4_b4_c4_hh7(self):
    # Dạng 7: Bài toán liên quan đến phân giác ngoài và khoảng cách
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        kc = random.randint(3, 8)
        goc_a = random.choice([50, 60, 70])

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,0);\n'
            '\\coordinate (B) at (2.5,0);\n'
            '\\coordinate (C) at (1.2,2.2);\n'
            '\\coordinate (I) at (4.2,2.1);\n'
            '\\coordinate (D) at (4.2,0);\n'
            '\\coordinate (E) at (1.92,0.98);\n'
            '\\coordinate (F) at (2.25,4.12);\n'
            '\\draw[line width=1pt] (A)--(5,0) node[below] {$x$};\n'
            '\\draw[line width=1pt] (A)--(2.8,5.13) node[above left] {$y$};\n'
            '\\draw[line width=1pt] (B)--(C);\n'
            '\\draw[line width=1pt] (A)--(I) (B)--(I) (C)--(I);\n'
            '\\draw[line width=1pt, dashed] (I)--(D) (I)--(E) (I)--(F);\n'
            '\\fill (A) circle (1pt) node[below left] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\fill (I) circle (1pt) node[right] {$I$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[left] {$E$};\n'
            '\\fill (F) circle (1pt) node[above left] {$F$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có $\\widehat{BAC} = %s^\\circ$. Tia phân giác trong của góc $A$ cắt tia phân giác ngoài tại đỉnh $B$ ở điểm $I$. '
            'Kẻ $ID \\perp AB$ tại $D$ ($D$ thuộc tia đối của tia $BA$), $IE \\perp BC$ tại $E$ và $IF \\perp AC$ tại $F$ ($F$ thuộc tia đối của tia $CA$). Biết $ID = %s\\text{ cm}$.\\* '
            'a) Chứng minh $ID = IE$ và $ID = IF$, từ đó tính tổng $ID + IE + IF$.\\* '
            'b) Chứng minh tia $CI$ là tia phân giác góc ngoài tại đỉnh $C$ của $\\Delta ABC$.'
            '%s'
            % (goc_a, kc, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta IBD$ và $\\Delta IBE$ & $\\widehat{IDB} = \\widehat{IEB} = 90^\\circ$; $IB$ chung; $\\widehat{IBD} = \\widehat{IBE}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '$\\Delta IAD$ và $\\Delta IAF$ & $\\widehat{IDA} = \\widehat{IFA} = 90^\\circ$; $IA$ chung; $\\widehat{IAD} = \\widehat{IAF}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '$\\Delta ICE$ và $\\Delta ICF$ & $\\widehat{IEC} = \\widehat{IFC} = 90^\\circ$; $IC$ chung; $IE = IF$ & Cạnh huyền -- cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta IBD$ (vuông tại $D$) và $\\Delta IBE$ (vuông tại $E$), có $IB$ là cạnh huyền chung và $\\widehat{IBD} = \\widehat{IBE}$ (vì $BI$ là tia phân giác góc ngoài tại đỉnh $B$).\\* '
            'Vậy $\\Delta IBD = \\Delta IBE$ (cạnh huyền -- góc nhọn), suy ra $ID = IE = %s\\text{ cm}$.\\* '
            'Xét hai tam giác vuông $\\Delta IAD$ (vuông tại $D$) và $\\Delta IAF$ (vuông tại $F$), có $IA$ là cạnh huyền chung và $\\widehat{IAD} = \\widehat{IAF}$ (vì $AI$ là tia phân giác trong của $\\widehat{BAC}$).\\* '
            'Vậy $\\Delta IAD = \\Delta IAF$ (cạnh huyền -- góc nhọn), suy ra $ID = IF = %s\\text{ cm}$.\\* '
            'Tổng độ dài: $ID + IE + IF = %s + %s + %s = %s\\text{ (cm)}$.\n'
            '\\item Từ câu a), ta suy ra $IE = IF$ (vì cùng bằng $ID$).\\* '
            'Xét hai tam giác vuông $\\Delta ICE$ (vuông tại $E$) và $\\Delta ICF$ (vuông tại $F$), có $IC$ là cạnh huyền chung và $IE = IF$.\\* '
            'Vậy $\\Delta ICE = \\Delta ICF$ (cạnh huyền -- cạnh góc vuông), suy ra $\\widehat{ICE} = \\widehat{ICF}$.\\* '
            'Do đó tia $CI$ là tia phân giác của góc ngoài tại đỉnh $C$ của $\\Delta ABC$.\n'
            '\\end{enumEX}'
            % (kc, kc, kc, kc, kc, 3 * kc)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
