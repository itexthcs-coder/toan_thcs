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

def bt_dang5_p4_b3_c4_hh7(self):
    # Dạng 5: Sử dụng tính chất đường thẳng song song
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_AC = random.randint(6, 12)
        len_AE = random.randint(2, len_AC - 2)
        len_EM = random.randint(3, 7)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2);\n"
            "\\coordinate (C) at (3,2);\n"
            "\\coordinate (B) at (-1.5,0);\n"
            "\\coordinate (D) at (-4.5,0);\n"
            "\\coordinate (M) at ($(B)!0.5!(C)$);\n"
            "\\coordinate (E) at ($(A)!0.4!(C)$);\n"
            "\\coordinate (F) at ($(D)!0.4!(B)$);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D)--(A) (E)--(F);\n"
            "\\fill (A) circle (1pt) node[above] {$A$};\n"
            "\\fill (C) circle (1pt) node[above] {$C$};\n"
            "\\fill (B) circle (1pt) node[below] {$B$};\n"
            "\\fill (D) circle (1pt) node[below] {$D$};\n"
            "\\fill (M) circle (1pt) node[below right] {$M$};\n"
            "\\fill (E) circle (1pt) node[above] {$E$};\n"
            "\\fill (F) circle (1pt) node[below] {$F$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Cho $\\Delta ABC$ có $AC = %s\\text{ cm}$ và $M$ là trung điểm của cạnh $BC$. Qua $B$ vẽ đường thẳng song song với $AC$, cắt tia $AM$ tại điểm $D$. \\\\*
            a) Chứng minh rằng $\\Delta AMC = \\Delta DMB$, từ đó suy ra độ dài đoạn thẳng $BD$. \\\\*
            b) Trên đoạn thẳng $AC$ lấy điểm $E$, trên đoạn thẳng $BD$ lấy điểm $F$ sao cho $AE = DF = %s\\text{ cm}$. Chứng minh ba điểm $E, M, F$ thẳng hàng và tính độ dài $MF$ biết $EM = %s\\text{ cm}$.
            %s'''
            % (len_AC, len_AE, len_EM, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì $BD // AC$ nên $\\widehat{ACM} = \\widehat{DBM}$ (hai góc so le trong).\\\\*
            Xét $\\Delta AMC$ và $\\Delta DMB$ có:\\\\*
            $\\widehat{ACM} = \\widehat{DBM}$ (chứng minh trên);\\\\*
            $MC = MB$ (vì $M$ là trung điểm của $BC$);\\\\*
            $\\widehat{AMC} = \\widehat{DMB}$ (hai góc đối đỉnh).\\\\*
            Vậy $\\Delta AMC = \\Delta DMB$ (g.c.g).\\\\*
            Suy ra $BD = AC = %s\\text{ cm}$ (hai cạnh tương ứng).
            \\item Từ $\\Delta AMC = \\Delta DMB$ suy ra $MA = MD$ (hai cạnh tương ứng) và $\\widehat{MAC} = \\widehat{MDB}$ (hai góc tương ứng).\\\\*
            Xét $\\Delta AME$ và $\\Delta DMF$ có:\\\\*
            $AE = DF = %s\\text{ cm}$ (theo giả thiết);\\\\*
            $\\widehat{EAM} = \\widehat{FDM}$ (chứng minh trên);\\\\*
            $MA = MD$ (chứng minh trên).\\\\*
            Vậy $\\Delta AME = \\Delta DMF$ (c.g.c).\\\\*
            Suy ra $\\widehat{AME} = \\widehat{DMF}$ (hai góc tương ứng) và $MF = EM = %s\\text{ cm}$ (hai cạnh tương ứng).\\\\*
            Mà $A, M, D$ thẳng hàng ($M$ nằm giữa $A$ và $D$) nên $\\widehat{AME} + \\widehat{EMD} = 180^\\circ$ (hai góc kề bù).\\\\*
            Do đó $\\widehat{DMF} + \\widehat{EMD} = 180^\\circ \\Rightarrow \\widehat{EMF} = 180^\\circ$.\\\\*
            Vậy ba điểm $E, M, F$ thẳng hàng.
            \\end{enumEX}'''
            % (len_AC, len_AE, len_EM)
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
