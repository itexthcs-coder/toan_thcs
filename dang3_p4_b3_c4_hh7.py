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

def bt_dang3_p4_b3_c4_hh7(self):
    # Dạng 3: Kĩ thuật cộng góc tạo góc xen giữa
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_AB = random.randint(4, 9)
        len_AD = random.randint(3, 8)
        len_CD = random.randint(6, 13)
        ang_ACD = random.choice([25, 30, 35, 40])

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,1.5);\n"
            "\\coordinate (B) at (-1.4,-0.8);\n"
            "\\coordinate (C) at (1.4,-0.8);\n"
            "\\coordinate (D) at (-1.8,2.6);\n"
            "\\coordinate (E) at (1.8,2.6);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(D) (A)--(E) (B)--(E) (C)--(D);\n"
            "\\fill (A) circle (1pt) node[below] {$A$};\n"
            "\\fill (B) circle (1pt) node[below left] {$B$};\n"
            "\\fill (C) circle (1pt) node[below right] {$C$};\n"
            "\\fill (D) circle (1pt) node[above left] {$D$};\n"
            "\\fill (E) circle (1pt) node[above right] {$E$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ có $AB = AC = %s\\text{ cm}$. Về phía ngoài của $\\Delta ABC$, vẽ hai tia $Ax$ và $Ay$ sao cho $\\widehat{BAx} = \\widehat{CAy} = 90^\\circ$. Trên tia $Ax$ lấy điểm $D$, trên tia $Ay$ lấy điểm $E$ sao cho $AD = AE = %s\\text{ cm}$. \\\\*
            a) Chứng minh rằng $\\widehat{BAE} = \\widehat{CAD}$. \\\\*
            b) Chứng minh $\\Delta ABE = \\Delta ACD$, từ đó tính độ dài $BE$ và số đo $\\widehat{ABE}$ biết $CD = %s\\text{ cm}$ và $\\widehat{ACD} = %s^\\circ$.
            %s'''
            % (len_AB, len_AD, len_CD, ang_ACD, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì tia $Ax$ và tia $Ay$ vẽ về phía ngoài của $\\Delta ABC$ nên tia $AC$ nằm giữa hai tia $AB, Ay$ và tia $AB$ nằm giữa hai tia $AC, Ax$.\\\\*
            Ta có: $\\widehat{BAE} = \\widehat{BAC} + \\widehat{CAy} = \\widehat{BAC} + 90^\\circ$.\\\\*
            Và $\\widehat{CAD} = \\widehat{BAC} + \\widehat{BAx} = \\widehat{BAC} + 90^\\circ$.\\\\*
            Suy ra $\\widehat{BAE} = \\widehat{CAD}$.
            \\item Xét $\\Delta ABE$ và $\\Delta ACD$ có:\\\\*
            $AB = AC = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{BAE} = \\widehat{CAD}$ (chứng minh ở câu a);\\\\*
            $AE = AD = %s\\text{ cm}$ (theo giả thiết).\\\\*
            Vậy $\\Delta ABE = \\Delta ACD$ (c.g.c).\\\\*
            Từ đó suy ra:\\\\*
            - $BE = CD = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\*
            - $\\widehat{ABE} = \\widehat{ACD} = %s^\\circ$ (hai góc tương ứng).
            \\end{enumEX}'''
            % (len_AB, len_AD, len_CD, ang_ACD)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
