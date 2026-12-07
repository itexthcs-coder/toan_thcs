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

def bt_dang10_p4_b4_c4_hh7(self):
    # Dạng 10: Đường cao và đối xứng qua chân đường cao
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ah = random.randint(4, 8)
        hc = random.randint(5, 10)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (A) at (0,2.5);\n'
            '\\coordinate (D) at (0,-2.5);\n'
            '\\coordinate (C) at (3.5,0);\n'
            '\\coordinate (E) at (-3.5,0);\n'
            '\\coordinate (B) at (-1.5,0);\n'
            '\\coordinate (F) at (1.18,1.65);\n'
            '\\coordinate (G) at (-1.18,-1.65);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A)--(D) (E)--(C) (D)--(E);\n'
            '\\draw[line width=1pt, dashed] (F)--(G);\n'
            '\\fill (H) circle (1pt) node[below right] {$H$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (C) circle (1pt) node[right] {$C$};\n'
            '\\fill (E) circle (1pt) node[left] {$E$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (F) circle (1pt) node[above right] {$F$};\n'
            '\\fill (G) circle (1pt) node[below left] {$G$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác nhọn $ABC$ ($AB < AC$), đường cao $AH = %s\\text{ cm}$, biết $HC = %s\\text{ cm}$. '
            'Trên tia đối của tia $HA$ lấy điểm $D$ sao cho $HD = HA$. Trên tia đối của tia $HC$ lấy điểm $E$ sao cho $HE = HC$.\\* '
            'a) Chứng minh $\\Delta AHC = \\Delta DHE$ và $AC // DE$.\\* '
            'b) Kẻ $HF \\perp AC$ tại $F$ và $HG \\perp DE$ tại $G$. Chứng minh ba điểm $F, H, G$ thẳng hàng.'
            '%s'
            % (ah, hc, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta AHC$ và $\\Delta DHE$ & $\\widehat{AHC} = \\widehat{DHE} = 90^\\circ$; $HA = HD = %s\\text{ cm}$; $HC = HE = %s\\text{ cm}$ & Hai cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '$\\Delta HFA$ và $\\Delta HGD$ & $\\widehat{HFA} = \\widehat{HGD} = 90^\\circ$; $HA = HD = %s\\text{ cm}$; $\\widehat{HAF} = \\widehat{HDG}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $AH$ là đường cao nên $\\widehat{AHC} = \\widehat{DHE} = 90^\\circ$.\\* '
            'Xét hai tam giác vuông $\\Delta AHC$ (vuông tại $H$) và $\\Delta DHE$ (vuông tại $H$), ta có:\\* '
            '$HA = HD = %s\\text{ cm}$; $HC = HE = %s\\text{ cm}$ (theo giả thiết).\\* '
            'Vậy $\\Delta AHC = \\Delta DHE$ (hai cạnh góc vuông).\\* '
            'Suy ra $\\widehat{HAC} = \\widehat{HDE}$ (hai góc tương ứng). Mà hai góc này ở vị trí so le trong nên $AC // DE$.\n'
            '\\item Xét hai tam giác vuông $\\Delta HFA$ (vuông tại $F$) và $\\Delta HGD$ (vuông tại $G$), ta có:\\* '
            '$HA = HD = %s\\text{ cm}$ (giả thiết);\\* '
            '$\\widehat{HAF} = \\widehat{HDG}$ (vì $\\widehat{HAC} = \\widehat{HDE}$).\\* '
            'Vậy $\\Delta HFA = \\Delta HGD$ (cạnh huyền -- góc nhọn), suy ra $\\widehat{AHF} = \\widehat{DHG}$.\\* '
            'Ta có $\\widehat{FHG} = \\widehat{FHC} + \\widehat{CHD} + \\widehat{DHG} = \\widehat{FHC} + 90^\\circ + \\widehat{AHF} = (\\widehat{FHC} + \\widehat{AHF}) + 90^\\circ = 90^\\circ + 90^\\circ = 180^\\circ$.\\* '
            'Vậy ba điểm $F, H, G$ thẳng hàng.\n'
            '\\end{enumEX}'
            % (ah, hc, ah, ah, hc, ah)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
