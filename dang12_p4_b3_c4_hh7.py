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

def bt_dang12_p4_b3_c4_hh7(self):
    # Dạng 12: Khai thác điểm nằm trong tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ang_ABC = random.choice([55, 60, 65, 70])
        ang_MBC = random.choice([20, 25, 30])
        ang_ABM = ang_ABC - ang_MBC
        len_BC = random.choice([6, 8, 10, 12])
        len_BH = len_BC // 2

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,3.2);\n"
            "\\coordinate (B) at (-2,0);\n"
            "\\coordinate (C) at (2,0);\n"
            "\\coordinate (M) at (0,1.2);\n"
            "\\coordinate (H) at (0,0);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (M)--(B) (M)--(C) (A)--(H);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (M) circle (1pt) node[above right] {$M$};\n"
            "\\fill (H) circle (1pt) node[below] {$H$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ có $AB = AC$, $\\widehat{ABC} = \\widehat{ACB} = %s^\\circ$ và $BC = %s\\text{ cm}$. Lấy điểm $M$ nằm bên trong tam giác sao cho $\\widehat{MBC} = \\widehat{MCB} = %s^\\circ$ và $MB = MC$. Tia $AM$ cắt cạnh $BC$ tại $H$. \\\\*
            a) Tính số đo $\\widehat{ABM}$ và chứng minh rằng $\\Delta ABM = \\Delta ACM$. \\\\*
            b) Chứng minh $\\Delta ABH = \\Delta ACH$, từ đó suy ra $AH \\perp BC$ và tính độ dài đoạn thẳng $BH$.
            %s'''
            % (ang_ABC, len_BC, ang_MBC, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì điểm $M$ nằm bên trong $\\Delta ABC$ nên tia $BM$ nằm giữa hai tia $BA$ và $BC$.\\\\*
            Ta có $\\widehat{ABM} = \\widehat{ABC} - \\widehat{MBC} = %s^\\circ - %s^\\circ = %s^\\circ$.\\\\*
            Tương tự $\\widehat{ACM} = \\widehat{ACB} - \\widehat{MCB} = %s^\\circ - %s^\\circ = %s^\\circ$. Do đó $\\widehat{ABM} = \\widehat{ACM}$.\\\\*
            Xét $\\Delta ABM$ và $\\Delta ACM$ có:\\\\*
            $AB = AC$ (theo giả thiết);\\\\*
            $\\widehat{ABM} = \\widehat{ACM} = %s^\\circ$ (chứng minh trên);\\\\*
            $MB = MC$ (theo giả thiết).\\\\*
            Vậy $\\Delta ABM = \\Delta ACM$ (c.g.c).
            \\item Từ $\\Delta ABM = \\Delta ACM$ suy ra $\\widehat{BAM} = \\widehat{CAM}$ (hai góc tương ứng), hay $\\widehat{BAH} = \\widehat{CAH}$.\\\\*
            Xét $\\Delta ABH$ và $\\Delta ACH$ có:\\\\*
            $AB = AC$ (theo giả thiết);\\\\*
            $\\widehat{BAH} = \\widehat{CAH}$ (chứng minh trên);\\\\*
            $AH$ là cạnh chung.\\\\*
            Vậy $\\Delta ABH = \\Delta ACH$ (c.g.c).\\\\*
            Suy ra $\\widehat{AHB} = \\widehat{AHC}$ (hai góc tương ứng) và $BH = CH$ (hai cạnh tương ứng).\\\\*
            Mà $\\widehat{AHB} + \\widehat{AHC} = 180^\\circ$ (hai góc kề bù) nên $\\widehat{AHB} = \\widehat{AHC} = 90^\\circ \\Rightarrow AH \\perp BC$.\\\\*
            Vì $H$ nằm giữa $B$ và $C$ và $BH = CH$ nên $BH = \\dfrac{BC}{2} = \\dfrac{%s}{2} = %s\\text{ cm}$.
            \\end{enumEX}'''
            % (ang_ABC, ang_MBC, ang_ABM, ang_ABC, ang_MBC, ang_ABM, ang_ABM, len_BC, len_BH)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
