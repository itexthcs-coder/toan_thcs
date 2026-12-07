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

def bt_dang14_p4_b4_c4_hh7(self):
    # Dạng 14: Hai đường cao và dựng đoạn thẳng bằng nhau tạo tam giác vuông cân
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = random.randint(4, 7)
        ac = ab + random.randint(2, 5)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (A) at (1.5,3);\n'
            '\\coordinate (D) at (2.82,1.41);\n'
            '\\coordinate (E) at (0.8,1.6);\n'
            '\\coordinate (M) at (-2.4,-1.2);\n'
            '\\coordinate (N) at (3.2,-1.6);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (M)--(D) (N)--(E);\n'
            '\\draw[line width=1pt, dashed] (A)--(M) (A)--(N) (M)--(N);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\fill (D) circle (1pt) node[above right] {$D$};\n'
            '\\fill (E) circle (1pt) node[above left] {$E$};\n'
            '\\fill (M) circle (1pt) node[below left] {$M$};\n'
            '\\fill (N) circle (1pt) node[below right] {$N$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác nhọn $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ và hai đường cao $BD, CE$. '
            'Trên tia đối của tia $BD$ lấy điểm $M$ sao cho $BM = AC$. Trên tia đối của tia $CE$ lấy điểm $N$ sao cho $CN = AB$.\\* '
            'a) Chứng minh $\\widehat{ABM} = \\widehat{ACN}$.\\* '
            'b) Chứng minh $\\Delta ABM = \\Delta NCA$, từ đó suy ra $\\Delta AMN$ là tam giác vuông cân tại $A$.'
            '%s'
            % (ab, ac, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta ABD$ và $\\Delta ACE$ (vuông) & $\\widehat{ADB} = \\widehat{AEC} = 90^\\circ$; $\\widehat{BAC}$ chung & Suy ra $\\widehat{ABD} = \\widehat{ACE}$ \\\\ \n'
            '\\hline\n'
            '$\\Delta ABM$ và $\\Delta NCA$ & $AB = NC = %s\\text{ cm}$; $\\widehat{ABM} = \\widehat{NCA}$; $BM = CA = %s\\text{ cm}$ & Cạnh -- góc -- cạnh \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Trong tam giác vuông $\\Delta ABD$ vuông tại $D$, ta có $\\widehat{ABD} + \\widehat{BAD} = 90^\\circ$.\\* '
            'Trong tam giác vuông $\\Delta ACE$ vuông tại $E$, ta có $\\widehat{ACE} + \\widehat{CAE} = 90^\\circ$.\\* '
            'Suy ra $\\widehat{ABD} = \\widehat{ACE}$ (cùng phụ với $\\widehat{BAC}$).\\* '
            'Vì $\\widehat{ABM}$ kề bù với $\\widehat{ABD}$ và $\\widehat{ACN}$ kề bù với $\\widehat{ACE}$ nên $\\widehat{ABM} = 180^\\circ - \\widehat{ABD} = 180^\\circ - \\widehat{ACE} = \\widehat{ACN}$.\n'
            '\\item Xét $\\Delta ABM$ và $\\Delta NCA$, ta có:\\* '
            '$AB = NC = %s\\text{ cm}$ (theo giả thiết);\\* '
            '$\\widehat{ABM} = \\widehat{NCA}$ (chứng minh trên);\\* '
            '$BM = CA = %s\\text{ cm}$ (theo giả thiết).\\* '
            'Vậy $\\Delta ABM = \\Delta NCA$ (c.g.c), suy ra $AM = AN$ và $\\widehat{BAM} = \\widehat{CNA}$.\\* '
            'Trong tam giác vuông $\\Delta AEN$ vuông tại $E$, ta có $\\widehat{EAN} + \\widehat{ENA} = 90^\\circ$.\\* '
            'Mà $\\widehat{ENA} = \\widehat{CNA} = \\widehat{BAM}$ nên $\\widehat{MAN} = \\widehat{BAM} + \\widehat{EAN} = \\widehat{ENA} + \\widehat{EAN} = 90^\\circ$.\\* '
            'Kết hợp $AM = AN$ và $\\widehat{MAN} = 90^\\circ$, suy ra $\\Delta AMN$ là tam giác vuông cân tại $A$.\n'
            '\\end{enumEX}'
            % (ab, ac, ab, ac)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
