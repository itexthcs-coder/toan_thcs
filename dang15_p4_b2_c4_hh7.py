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

def bt_dang15_p4_b2_c4_hh7(self):
    # Dạng 15: Phân chia góc nhờ đường phụ trong tam giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab_val = random.choice([6, 7, 8])
        db_val = random.choice([4, 5])
        goc_bac = random.choice([50, 60, 70, 80])
        goc_bah = goc_bac // 2
        goc_b = 90 - goc_bah

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (B) at (0,0);\n'
            '\\coordinate (C) at (4.4,0);\n'
            '\\coordinate (H) at (2.2,0);\n'
            '\\coordinate (A) at (2.2,3.4);\n'
            '\\coordinate (D) at (2.2,1.4);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle (A)--(H) (B)--(D)--(C);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (D) circle (1pt) node[right] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho tam giác $ABC$ có $AB = AC = %s\\text{ cm}$ và $\\widehat{BAC} = %s^\\circ$. Gọi $D$ là một điểm nằm trong tam giác sao cho $DB = DC = %s\\text{ cm}$. Tia $AD$ cắt cạnh $BC$ tại điểm $H$.\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng $\\Delta ABD = \\Delta ACD$, từ đó suy ra tia $AH$ là tia phân giác của góc $\\widehat{BAC}$.
            \\item Chứng minh rằng $\\widehat{AHB} = \\widehat{AHC} = 90^\\circ$ (hay $AH \\perp BC$).
            \\item Tính số đo góc $\\widehat{ABH}$.
            \\end{enumEX}'''
            % (ab_val, goc_bac, db_val, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta ABD$ và $\\Delta ACD$ có:\\*
            $AB = AC = %s\\text{ cm}$ (giả thiết);\\*
            $DB = DC = %s\\text{ cm}$ (giả thiết);\\*
            $AD$ là cạnh chung.\\*
            Vậy $\\Delta ABD = \\Delta ACD$ (c.c.c).\\*
            Suy ra $\\widehat{BAD} = \\widehat{CAD}$, hay $\\widehat{BAH} = \\widehat{CAH}$.\\*
            Vì điểm $D$ nằm trong tam giác $ABC$ nên tia $AH$ nằm giữa hai tia $AB$ và $AC$. Do đó tia $AH$ là tia phân giác của góc $\\widehat{BAC}$.
            \\item Từ $\\Delta ABD = \\Delta ACD$ (chứng minh ở câu a) suy ra $\\widehat{BDA} = \\widehat{CDA}$.\\*
            Vì tia $DH$ là tia đối của tia $DA$ nên hai góc kề bù với hai góc bằng nhau cũng bằng nhau: $\\widehat{BDH} = \\widehat{CDH}$.\\*
            Xét $\\Delta BDH$ và $\\Delta CDH$, ta cũng suy ra qua trường hợp bằng nhau và tổng ba góc trong tam giác: vì $\\widehat{ABH} = \\widehat{ACH} = %s^\\circ$ và $\\widehat{BAH} = \\widehat{CAH} = %s^\\circ$ nên:\\*
            $\\widehat{AHB} = 180^\\circ - %s^\\circ - %s^\\circ = 90^\\circ$ và $\\widehat{AHC} = 180^\\circ - %s^\\circ - %s^\\circ = 90^\\circ$.\\*
            Vậy $\\widehat{AHB} = \\widehat{AHC} = 90^\\circ$, hay $AH \\perp BC$.
            \\item Vì $AH$ là tia phân giác của góc $\\widehat{BAC}$ nên $\\widehat{BAH} = \\widehat{CAH} = \\dfrac{%s^\\circ}{2} = %s^\\circ$.\\*
            Trong tam giác vuông $ABH$ vuông tại $H$, ta có:\\*
            $\\widehat{ABH} = 90^\\circ - \\widehat{BAH} = 90^\\circ - %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (ab_val, db_val, goc_b, goc_bah, goc_bah, goc_b, goc_bah, goc_b, goc_bac, goc_bah, goc_bah, goc_b)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
